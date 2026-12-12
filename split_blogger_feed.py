import base64
import os
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse

FEED_FILE = "feed.atom"
POSTS_DIR = "_posts"
DRAFTS_DIR = "_drafts"
ASSETS_DIR = "assets/images"

NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "blogger": "http://schemas.google.com/blogger/2018",
}


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "untitled"


class BloggerHTMLCleaner(HTMLParser):
    VOID_TAGS = {
        "area", "base", "br", "col", "embed", "hr", "img",
        "input", "link", "meta", "param", "source", "track", "wbr",
    }

    def __init__(self, post_slug: str):
        super().__init__(convert_charrefs=False)
        self.post_slug = post_slug
        self.img_dir = os.path.join(ASSETS_DIR, post_slug)
        self.extracted_files = []
        self.embedded_counter = 1
        self.out = []

    def _rewrite_img_src(self, src: str) -> str:
        src = src.strip()
        if not src:
            return src

        if src.startswith("data:image/"):
            match = re.match(r"data:image/([a-zA-Z0-9+.-]+);base64,(.*)", src, re.DOTALL)
            if match:
                ext = match.group(1).split("+")[0]
                if ext == "jpeg":
                    ext = "jpg"
                b64_data = match.group(2)
                filename = f"embedded_{self.embedded_counter:02d}.{ext}"
                self.embedded_counter += 1

                os.makedirs(self.img_dir, exist_ok=True)
                out_path = os.path.join(self.img_dir, filename)
                with open(out_path, "wb") as f:
                    f.write(base64.b64decode(b64_data))

                self.extracted_files.append(out_path)
                return f"/assets/images/{self.post_slug}/{filename}"

        if src.startswith("file:///"):
            orig_name = os.path.basename(src.replace("\\", "/"))
            return f"/assets/images/{self.post_slug}/{orig_name}"

        parsed = urlparse(src)
        orig_name = unquote(os.path.basename(parsed.path))
        if orig_name:
            return f"/assets/images/{self.post_slug}/{orig_name}"
        return src

    def handle_starttag(self, tag, attrs):
        tag_lower = tag.lower()
        clean_attrs = []

        for k, v in attrs:
            k_lower = k.lower()
            if k_lower == "style":
                continue
            if k_lower == "class" and v and (v.startswith("Mso") or v == "separator"):
                continue
            if tag_lower == "img" and k_lower in ("border", "width", "height"):
                continue

            if tag_lower == "img" and k_lower == "src" and v:
                v = self._rewrite_img_src(v)
            elif tag_lower == "a" and k_lower == "href" and v:
                if "googleusercontent.com" in v or "blogspot.com" in v:
                    orig_name = unquote(os.path.basename(urlparse(v).path))
                    if orig_name:
                        v = f"/assets/images/{self.post_slug}/{orig_name}"

            if v is None:
                clean_attrs.append(k)
            else:
                escaped_v = v.replace('"', "&quot;")
                clean_attrs.append(f'{k}="{escaped_v}"')

        attr_str = (" " + " ".join(clean_attrs)) if clean_attrs else ""
        if tag_lower in self.VOID_TAGS:
            self.out.append(f"<{tag}{attr_str} />")
        else:
            self.out.append(f"<{tag}{attr_str}>")

    def handle_endtag(self, tag):
        if tag.lower() not in self.VOID_TAGS:
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        self.out.append(data)

    def handle_entityref(self, name):
        self.out.append(f"&{name};")

    def handle_charref(self, name):
        self.out.append(f"&#{name};")


def clean_blogger_html(raw_html: str, post_slug: str) -> tuple[str, list[str]]:
    if not raw_html or not raw_html.strip():
        return "", []

    # Strip MS Office conditional comments, <style>, and <xml> blocks
    cleaned = re.sub(r"<!--\[if[^\]]*\]>.*?<!\[endif\]-->", "", raw_html, flags=re.DOTALL | re.IGNORECASE)
    cleaned = re.sub(r"<style[^>]*>.*?</style>", "", cleaned, flags=re.DOTALL | re.IGNORECASE)
    cleaned = re.sub(r"<xml[^>]*>.*?</xml>", "", cleaned, flags=re.DOTALL | re.IGNORECASE)

    parser = BloggerHTMLCleaner(post_slug)
    parser.feed(cleaned)
    body_html = "".join(parser.out).strip()

    # Unwrap outer Blogger <div> wrapper if present
    body_html = re.sub(r"^<div[^>]*>\s*", "", body_html)
    body_html = re.sub(r"\s*</div>\s*$", "", body_html)
    return body_html.strip(), parser.extracted_files


def main():
    os.makedirs(POSTS_DIR, exist_ok=True)
    os.makedirs(DRAFTS_DIR, exist_ok=True)

    tree = ET.parse(FEED_FILE)
    root = tree.getroot()

    post_count = 0
    for entry in root.findall("atom:entry", NS):
        etype = entry.find("blogger:type", NS)
        if etype is None or etype.text != "POST":
            continue

        status_el = entry.find("blogger:status", NS)
        status = status_el.text if status_el is not None else "LIVE"

        title_el = entry.find("atom:title", NS)
        title = (title_el.text or "Untitled").strip()
        post_slug = slugify(title)

        pub_el = entry.find("atom:published", NS)
        pub_date = (pub_el.text or "2015-01-01T00:00:00Z")[:10]

        tags = [
            c.attrib["term"].strip()
            for c in entry.findall("atom:category", NS)
            if c.attrib.get("term")
        ]

        content_el = entry.find("atom:content", NS)
        raw_html = content_el.text if content_el is not None else ""
        cleaned_html, extracted = clean_blogger_html(raw_html, post_slug)

        escaped_title = title.replace('"', '\\"')
        yaml_lines = [
            "---",
            f'title: "{escaped_title}"',
            f"date: {pub_date}",
            "categories:",
            "  - Security",
        ]
        if tags:
            yaml_lines.append("tags:")
            for t in tags:
                yaml_lines.append(f"  - {slugify(t)}")
        yaml_lines.append("---\n")

        out_dir = DRAFTS_DIR if status == "DRAFT" else POSTS_DIR
        out_filename = f"{post_slug}.md" if status == "DRAFT" else f"{pub_date}-{post_slug}.md"
        out_path = os.path.join(out_dir, out_filename)

        with open(out_path, "w", encoding="utf-8") as f:
            f.write("\n".join(yaml_lines) + "\n" + cleaned_html + "\n")

        post_count += 1
        print(f"Exported [{status}]: {out_path} (extracted {len(extracted)} embedded images)")

    print(f"\nDone. Exported {post_count} posts.")


if __name__ == "__main__":
    main()
