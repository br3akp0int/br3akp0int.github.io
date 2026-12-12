---
title: "Kicking XSS in the butt with React"
date: 2021-10-16
categories:
  - Security
tags:
  - application-security
  - xss
  - cross-site-scripting
  - react
  - react-security
---

By default, React DOM escapes any values embedded in JSX before rendering them. Thus it ensures that you can never inject anything that’s not explicitly written in your application. Everything is converted to a string before being rendered. In most cases, this helps prevent XSS (cross-site-scripting) attacks in react applications.

React elements are [immutable](https://en.wikipedia.org/wiki/Immutable_object). Once you create an element, you can’t change its children or attributes. An element is like a single frame in a movie: it represents the UI at a certain point in time.

With our knowledge so far, the only way to update the UI is to create a new element, and pass it to [`ReactDOM.render()`](https://reactjs.org/docs/react-dom.html#render).

React DOM compares the element and its children to the previous one and only applies the DOM updates necessary to bring the DOM to the desired state.

## Areas of Exploitation

All this said and done, there are still grey areas, where developers try to create a React component directly from user supplied objects, for instance. We discuss some of those use cases below to see the misconfigurations that can be abused by an attacker to still cause a cross-site scripting attack in the application context:

### 1. Unsafe Pre-rendering

While react is known for Isomorphic rendering feature, it is possible and has been so in some cases where the pre-rendering feature was implemented in an unsafe manner. In older Redux libraries, the pre-loaded state (carrying user supplied data) was directly loaded with `JSON.stringify`.

Any script injected in such a state would end up executing when rendered on client side.

_Note: This was later resolved by serializing the state on the server and then sending to client._

### 2. Improper use of `dangerouslySetInnerHTML`

When you use `dangerouslySetInnerHTML` you need to make sure the content doesn't contain any javascript. React can't do here anything for you as this if untreated will most probably lead to execution of the malicious script. One example of this vulnerability is shown below:

```
const aboutUserText = "<img onerror='alert(\"Hacked!\");' src='invalid-image' />";

class AboutUserComponent extends React.Component {
     render() {
       return (
        <div dangerouslySetInnerHTML={{"__html": aboutUserText}} />
    );
     }
}

ReactDOM.render(<AboutUserComponent />, document.querySelector("#app"))
```

### 3. URL inputs with a.href attribute

The use of the `href` attribute in the anchor tag is tricky when coding with React since this is not escaped by default. Hence, when `href` is being used to process a url, such as in the example below, this is most likely vulnerable and can be exploited:

```
#js
React.createElement('a', {href: "java[script]:alert(1337)"}, 'click')
```

Alternately, this can also be achieved with encoding such as:

```
#jsx
const userURL =  "data[:]text/html;base64,PHNjcmlwdD5hbGVydCgiSGFja2VkISIpOzwvc2NyaXB0Pg==";
const url = userWebsite.replace(/^(javascript\:)/, "");
return (
     <a href={userURL}>My Website</a>
)
```

### 4. Exposing User Controlled Property Attributes

When you build the code above, the JSX code such as ‘return’ translates to it’s javascript equivalent. Hence, when creating a react element, if you allow user inputs to any of the types, props or child nodes this can allow a script injection that executes on the client-side.

Let’s understand this step-by-step. For example, when using something like this in React:

```
#jsx
render() {
return <span>{attacker_supplied_value}</span>;
}
```

it could be converted to the below:

```
#js
React.createElement("span", null, attacker_supplied_value};
```

Hence, a code such as follows:

```
#jsx
const customPropsControledByAttacker = {
 dangerouslySetInnerHTML: {
   "__html": "<img onerror='alert(\"Hacked!\");' src='invalid-image' />"
 }
};

class Divider extends React.Component {
 render() {
   return (
     <div {...user_supplied_props} />
   );
 }
}
```

can allow an attacker to define a property that sets the `innerHTML` to attacker specified Javascript.

#### Passing objects as Children:

In some of the older versions of React, objects could be passed into child nodes made from user inputs. While attributes such as ‘dangerousInnerHTML’ may not be enabled by default, in such cases an attacker can craft an object that could set this property explicitly and then pass the malicious script for execution. Refer to this creative [hack](http://danlec.com/blog/xss-via-a-spoofed-react-element) by Daniel:

```
#js
{
_isReactElement: true,
_store: {},
type: "body",
props: {
dangerouslySetInnerHTML: {
__html:
"<h1>Arbitrary HTML</h1>
<script>alert('No CSP Support :(')</script>
<a href='hxxp://danlec[.]com'>link</a>"
}
}
}
```

*Note: This has been fixed in the later versions of react.*

***Controlling other Elements:***

Controlling other elements may not be as valuable to an attacker as the props themselves since that may result in a plain HTML element with no attributes.

***What’s with JSON Parsing:***

Some of the key windows of attack can be JSON Objects. And somehow this is a pattern I see goes beyond react itself. They have an abstract interface but a powerful interpretation on the server side. This is true for React, issues of deserialization in JAVA, GraphQL and some other frameworks as well.

So, when an attacker can define the JSON input to a property, similar possibilities exist:

```
#js
New_prop = JSON.parse(attacker_supplied_value)
|
React.createElement(type, new_prop)
```

Now this method can be used to ‘dangerously Set InnerHTML’ and provide the script of your choice.

***Will modern browsers protect me?***

While some of the tags do not execute in modern browsers, tags such as ‘formaction’ and ‘imports’ might still work given one or more of the above conditions exist for the respective react implementation.

### 5. Eval()

While the scope for eval is bigger than just XSS(looping, nesting issues, etc.), this is a possible, if not a very common method to use for exploiting XSS in react applications. In general, `eval()` executes the code it's passed, with the privileges of the caller. So if we can pass a javascript expression, it ends up evaluating the expression as well.

Similarly sometimes we tend to transpile a piece of JSXcode and pass the same to eval(). This should not be done with user supplied input.

## Kicking Off XSS with React:

From an attacker perspective, it is important to note that many of the react implementations are left as default and hence they could find any/some of the above misconfigurations and hence look for that instead.

Developers however, should stress upon proactively managing and avoiding such implementation and hence can use some of the below controls:

### 1. JSX Data Binding

This can be used to render the user supplied input as data but does not execute the code on the page. The JSX here tends to escape any such payload before reflecting on the page. IN this case the JSX parser does the job of differentiating and detecting the code/script elements supplied in the input and nullifies the effect. Check out the response when such data binding is enabled:

![JSX data binding escaping a payload](/assets/images/kicking-xss-in-the-butt-with-react/jsx_data_binding.jpg){: .img-shadow}

However, watch out for url inputs, those should be avoided or may need to be sanitised when present. Some ways to use data binding are as follows:

**Binding for HTML Elements: Using {} to place data in html elements**

```
#jsx
return (
{ data }
);
```

**Binding for Properties: When assigning key values, use variables**

E.g. `<li style={{ color: data }}>`

For further reference check out this comprehensive writeup on the subject of [Data Binding](https://pragmaticwebsecurity.com/articles/spasecurity/react-xss-part1.html) in React.

### 2. 3rd Party Libraries

Third party libraries such as domPurify should be used when it is necessary to use `dangerousInnerHTML` tags for any reason

[DOMPurify](https://www.npmjs.com/package/dompurify)

Use of ineffective libraries such as [react-html-parser](https://www.npmjs.com/package/react-html-parser), will result in running the script in `iframe` and invoking alert modal. Parsers do not scape all scripts, especially in `iframes`

```
#jsx
return (
  <div>
    {ReactHtmlParser('<iframe src="java[script]:alert(0)"></iframe>')}
  </div>;
```

**XSS Filters:**

You can consider using [XSSFilters](https://github.com/YahooArchive/xss-filters/wiki) as a dependency for your project. Although remember in general to not allow user supplied input into scriptable context when doing so since that defeats the purpose.

```text
npm install xss-filters –save
```

```
#html
<script src="dist/xss-filters.min.js"></script>
<script>
var usrInput = "...";
document.write('<h1> Hello, ' + xssFilters.inHTMLData(usrInput) + '!</h1>')
</script>
```

### 3. Safe Methods

When dealing with user supplied data in JSON.Stringify, remove HTML tags and other malicious characters. A better way of doing that would be to use [serialize-script](https://www.npmjs.com/package/serialize-javascript) such as :

First install the module with:

```text
npm install --save serialize-javascript
```

```
#js
var serialize = require('serialize-javascript');

serialize({
    str : 'string',
    num : 0,
    obj : { foo : ‘foo’},
    <Other attribs>
});
```

This helps with escaping the HTML elements and Javascript line terminators automatically.

## CONCLUSION

In general, it is recommended for developers to identify and avoid the above anti-patterns when coding in React. React, the language itself does not prevent XSS, but using it smartly can do that for us. Hence, some key things to keep in mind (when using react) to kick XSS in the butt would be as follows:

- Sanitize data when using dangerouslySetInnerHTML
- Do not trust HTML parsers to escape vulnerable scripts
- Avoid direct data injection into the DOM
- Render data in JSX when possible to use implemented security by React
- Do not pass user supplied strings to eval()
- Use XSS Filters: In any of the above cases, if nothing else is feasible or when using freeform text fields that need to be input to React for rendering, ensure using XSS filters(links in References below)

## UPGRADES:

As is expected, use the latest version possible to avoid any issues in the React framework itself. However, do upgrade the `react-dom` to version 16.0.1, 16.1.2, 16.2.1, 16.3.3, 16.4.2(at the time of writing) or higher if not done already.

*Note: This is still a matter of confusion amongst developers and has patchy documentation. This is my attempt to bring information around the subject at one place to demystify understanding on both offensive and defensive interpretations.*

## Appendix:

Strict Mode:

### Identifying unsafe lifecycles

In an interesting [blog post](https://reactjs.org/blog/2018/03/27/update-on-async-rendering.html), I stumbled upon certain legacy lifecycle methods are unsafe for use in async React applications. However, if your application uses third party libraries, it can be difficult to ensure that these lifecycles aren’t being used. Fortunately, strict mode can help with this!

When strict mode is enabled, React compiles a list of all class components using the unsafe lifecycles, and logs a warning message with information about these components, like so:

![Strict mode unsafe lifecycle warning](/assets/images/kicking-xss-in-the-butt-with-react/unsafeLifecycle_error.png){: .img-shadow}

## References:

- [JSX prevents injection attacks](https://reactjs.org/docs/introducing-jsx.html#jsx-prevents-injection-attacks)
- [Serialize JavaScript](https://github.com/yahoo/serialize-javascript)
- [Preventing XSS in React applications](https://dev.to/spukas/preventing-xss-in-react-applications-5f5j)
- [Daniel’s Bug](http://danlec.com/blog/xss-via-a-spoofed-react-element)
- [Yahoo XSS filters](https://github.com/YahooArchive/xss-filters)
- [React XSS cheatsheet](https://pragmaticwebsecurity.com/files/cheatsheets/reactxss.pdf)
