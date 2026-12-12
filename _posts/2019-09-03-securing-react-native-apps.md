---
title: "Securing React Native Apps"
date: 2019-09-03
categories:
  - Security
tags:
  - native
  - owasp-mobile-top-ten
  - application-security
  - obfuscation
  - secure-storage
  - ssl-pinning
  - ios-security
  - android-security
  - react-native
  - mobile
  - react
---

_A discourse on handling common mobile security risks through existing controls in React Native_

There is growing interest in using React Native for mobile development. It is swift easy to use and as performant as other languages such as swift/Objective-C or Java/Kotlin. Plus you can write your own Native module for React Native. It is being used by many companies now to build some of the most popular applications such as Facebook, Skype, Instagram, Airbnb, Walmart, UberEats and many others.

This being a favorite of many mobile developers, one question I often get asked is how do we secure development in React Native? Hence it is my attempt through this write-up to bring together some good resources and key ideas to keep in mind when using React Native for developing mobile apps for your client. Here we look from the perspective of OWASP Mobile Top Ten issues and see how we can address those when developing with React Native. This will help us resolve some of the low hanging fruits and common attack patterns for our mobile client/sever ecosystem allowing for secure development from the get go. So let's get started..

![React logo](/assets/images/securing-react-native-apps/1200px-React-icon.svg.png){: .img-shadow}

## Platform Usage: Setting Safe Defaults

There are many platform-based security controls that can help inherently secure your mobile client. However, when first packaged, many permissions get added to the app by Default which are not required by the app and can make the user vulnerable. Some of them are:

- READ_PHONE_STATE
- WRITE_EXTERNAL_STORAGE
- READ_EXTERNAL_STORAGE

Example of one such misconfiguration could be app data stored in external storage of the phone. Such data can be accessed by any rogue app in the user mobile device. Following shows how to get started with configuring these defaults:

### Android

Go to your Manifest file:

```
android/app/src/main/AndroidManifest.xml
```

Review the permissions allocated to the app and remove any unwanted permissions. Some default permissions to remove are:

```xml
uses-permission tools:node="remove" android:name="android.permission.READ_PHONE_STATE" />
+   <uses-permission tools:node="remove" android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
+   <uses-permission tools:node="remove" android:name="android.permission.READ_EXTERNAL_STORAGE" />
```

We can use the PermissionsAndroid module to ask user for permissions to app. When enabling “dangerous" permissions require a dialog prompt to be agreed to from user.

```js
import {PermissionsAndroid} from 'react-native';
request (permission, [rationale]);
```

```
PermissionsAndroid.RESULTS.GRANTED.
```

Do not ask permissions which do not have a rationale or functional requirement for the app to be enabled.

## Storage on Device

We often tend to store sensitive data in SQL databases, cookie stores, logs, SD Card, caches, etc. in plain text. When fetching and setting key values and other sensitive values from the storage, we should use secure methods that can do the job. NPM provides one such package called ‘react-native-secure-storage’, which can be used for secure storage of values in the app if need be.

### Installation and Linking

```
npm install react-native-secure-storage --save
yarn add react-native-secure-storage
react-native link react-native-secure-storage
```

Note: Please note this is applicable to AsyncStorage

Additionally, native methods such as getSupportedBiometryType can be used to enable second level authentication where needed in the workflow.

### Enabling react-native-secure-storage for your app

#### iOS

1. In XCode, in the project navigator, right click Libraries ➜ Add Files to [your project's name]
2. Go to node_modules ➜ react-native-secure-storage and add RNSecureStorage.xcodeproj
3. In XCode, in the project navigator, select your project. Add libRNSecureStorage.a to your project's Build Phases ➜ Link Binary With Libraries
4. Run your project (Cmd+R)<

#### Android

1. Open up android/app/src/main/java/[...]/MainActivity.java
   - Add import li.yunqi.RNSecureStoragePackage; to the imports at the top of the file
   - Add new RNSecureStoragePackage() to the list returned by the getPackages() method
2. Append the following lines to android/settings.gradle:

```
include ':react-native-secure-storage'
project(':react-native-secure-storage').projectDir = new File(rootProject.projectDir,     '../node_modules/react-native-secure-storage/android')
```

3. Insert the following lines inside the dependencies block in android/app/build.gradle:

```
compile project(':react-native-secure-storage')
```

Source: [react-native-secure-storage](https://www.npmjs.com/package/react-native-secure-storage)

For Usage and further details please refer to the source above.

## Securing Communication: SSL Pinning in React Native

When creating a mobile app, it is good idea to enable SSL Pinning. It’s good to use CA approved public key/certificate for pinning it to the app, however you may also use let’s encrypt in some cases.

### Installation & Linking

```
npm install react-native-ssl-pinning --save
```

for React Native 0.60.0 or later use:

```
react-native-ssl-pinning@latest
react-native link react-native-ssl-pinning
```

#### iOS

In XCode, in the project navigator, right click Libraries ➜ Add Files to [your project's name]

Go to node_modules ➜ react-native-ssl-pinning and add RNSslPinning.xcodeproj

In XCode, in the project navigator, select your project. Add libRNSslPinning.a to your project's Build Phases ➜ Link Binary With Libraries

Run your project (Cmd+R)<

#### Android

Add maven { url "https://jitpack.io" } to project level build.gradle like this:

```
allprojects {
    repositories {
        maven { url "https://jitpack.io" }
    }
}
```

Open up android/app/src/main/java/[...]/MainActivity.java

Add import com.toyberman.RNSslPinningPackage; to the imports at the top of the file

Add new RNSslPinningPackage() to the list returned by the getPackages() method

Append the following lines to android/settings.gradle:

```
include ':react-native-ssl-pinning'
project(':react-native-ssl-pinning').projectDir = new File(rootProject.projectDir, '../node_modules/react-native-ssl-pinning/android')
```

Fetch the respective dependencies via android/app/build.gradle:

```
compile project(':react-native-ssl-pinning')s
```

_Source: [react-native-ssl-pinning](https://github.com/MaxToyberman/react-native-ssl-pinning)_

## Authentication

No special authentication method is suggested when using React Native. Like all other languages, we need to arrive at the authentication standard which is robust and secure. If you are still looking for one, I have found something like Auth0 works well when implemented (and configured) correctly.

We can use JWT to set up an Auth0 type authentication for our application. The user requesting login to the application is redirected to Auth0’s login. Once successfully authenticated (with credentials) the client receives the ‘id’ and ‘access’ tokens which can then be used to fetch further resources from the server.

```js
import Auth from './auth';
…
const headers = () => ({
          'Content-Type': 'application/json',
           Accept: 'application/json',
            Authorization: `Bearer ${auth.getAccessToken()}`

});
```

Keep in mind though, that the concepts such as signing of the token are as important for the app as are for the desktop application. In general, for authentication, there is not much that is specific to React Native, hence I will keep it short.

## Biometric Authentication

Sometimes you may need to add/allow Biometric authentication to the users, as a first or even as a second factor authentication to access the app/app features. In such cases we often tend to use Local Authentication. The problem is that an attacker can spoof as a legitimate user by tampering the API response to show that its successful when it not.

### iOS

A better alternative is to use the KeyChain (detailed further below). When setting the key here the KeyChain.accessControl attributes to set could be any of the below values for Biometric:

- BIOMETRY_ANY
- BIOMETRY_CURRENT_SET
- BIOMETRY_ANY_OR_DEVICE_PASSCODE
- BIOMETRY_CURRENT_SET_OR_DEVICE_PASSCODE

One of the main reasons to use the Biometric mode is that it should ensure the presence of the device owner or user. Hence even when the device gets stolen, it could be used to ensure that an attacker is not able to access the app content directly. This can be done by setting the value of Keychain.ACCESSIBLE to

```
WHEN_PASSCODE_SET_THIS_DEVICE_ONLY
```

This is a relatively stricter constraint but ensures a lot of conditions that other values don’t.

## Cryptography: Use of React Native KeyChain

Insufficient cryptography can often be more dangerous since it gives a false sense of security for the system or variables, we may use it for. When building with mobile apps, the best thing would be to keep any kind of sensitive information away from the client. It is often wiser to. use standard encryption methods than inventing our own. Hence if we have to handle such information in the app it is often best to use the KeyChain. It helps with getting, setting sensitive information and also helps reset the same on the go.

```
yarn add react-native-keychain
import * as Keychain from 'react-native-keychain';
```

IMP: It is recommended to not store user credentials on a device. Instead use tokens or other forms of authentication and re-ask for user credentials before performing sensitive operations.

Various Keychain Authentication_Types available are as below:

- DEVICE_PASSCODE_OR_BIOMETRICS
- BIOMETRICS

### Android

The module will automatically use the appropriate CipherStorage implementation based on API level:

- API level 16-22 will en/de crypt using Facebook Conceal
- API level 23+ will en/de crypt using Android Keystore (Prefferred)

Encrypted data is stored in SharedPreferences.

One of the useful configurations that can be used for Android is ‘Security Levels’:

#### Security Levels (Android only)

If set, securityLevel parameter specifies minimum security level that the encryption key storage should guarantee for storing credentials to succeed.

- ANY - no security guarantees needed (default value); Credentials can be stored in FB Secure Storage;
- SECURE_SOFTWARE - requires for the key to be stored in the Android Keystore, separate from the encrypted data;
- SECURE_HARDWARE - requires for the key to be stored on a secure hardware (Trusted Execution Environment or Secure Environment).

### iOS

Shared Web Credentials: You can use this API and the iCloud keychain to bridge between your app and your website. In this case, the user does not need to login manually every time.

![Shared web credentials](/assets/images/securing-react-native-apps/Picture_1.png){: .img-shadow}

*Source:developer.apple.com*

## Authorization

We need to understand user permissions in the context of application ecosystem. The idea is to have a central authorization module to be referred to, every time a resource is requested. If we are using the OAuth authentication schema (discussed in Authentication section above), we should be able to retrieve ‘roles’ for a requesting user.

When a login is successful, it will return the id, access token, refresh token and access token expiry date. The access token will have roles. The server can now restrict access to only those resources as allowed to the role.

## Client Code Quality

We are generally familiar with quality issues in app code however, in the context of security it means having:

- Robust Application Logic
- Cleaner and Consistent Coding Pattern
- Handling Memory, Threads Efficiently
- Necessary Validations
- Data Being Segregated from Interpreter Code

Apart from manual reviews, it is a good practice to ensure you app code is reviewed by a SAST tool to verify for issues such as injections, buffer overflows, memory leaks and so on.

## Code Tampering: Rooting Detection

There are quite a few ways in which mobile app code can be tampered however this typically possible when the app executes within a rooted/jailbroken environment. Hence, to ensure the integrity of the original app it is suggested to use rooting detection.

Enabling Rooting detection for React Native can be done using the package:

```
react-native-is-device-rooted
npm install react-native-is-device-rooted --save
```

We start off with the installation of the package. This can be automatic in Android such as:

### Android

```
rnpm link react-native-is-device-rooted
```

However, this needs to be done manually for XCode. Add the below package from the node_modules:

### iOS

```
RNIsDeviceRooted.xcodeproj
```

This helps add a set of related libraries (libRNIsDeviceRooted.a) to your iOS project.

Once installed it can be imported and used to detect if the device on which the app is getting installed is rooted or not. Two key methods that can be called for this are:

```js
import RNIsDeviceRooted from 'react-native-isDeviceRooted';

RNIsDeviceRooted.isDeviceRooted();
RNIsDeviceRooted.isDeviceLocked();
```

For further details of usage and options refer to the package link in references below.

## Reverse Engineering: Enabling Obfuscation in React Native

One of the best ways to understand an app is to go through the source code. However, this is also one of the best ways to attack. If an attacker can convert the app binary to source code (reverse engineer) they can find the numerous ways to exploit vulnerable application logic, dependencies and libraries, steal sensitive information or even misuse metadata to carryout sophisticated attacks. In such cases, enabling Obfuscation for our code protects the app from being reverse engineered.

### Android

For all our native react code, we can use the ‘react-native-obfuscating-transformer’ provided as an npm package.

```
yarn add react-native-obfuscating-transformer --dev
npm install react-native-obfuscating-transformer --save-dev
```

Following this we can the rn-cli.config.js, transformer.js files to configure and provide the relevant. Options for obfuscating the project. One thing to keep in mind though is that not all options provided may be as functional as others. Some of them such as ‘stringArray’ are known to be tricky and should be carefully used.

In fact, options such as

- Trace
- emitObfuscatedFiles
- enableInDevelopment

seem to be more for debugging and should be set to ‘False’ until necessarily needed.

#### Proguard

This tool helps with code obfuscation as well as optimization and shrinking code and resources. It is integrated in Android SDK and can be enabled in your project to for appropriate obfuscation.

Enable Proguard in your build.gradle file:

```
def enableProguardInReleaseBuilds = true
```

In build types set the respective rules file such as:

```
buildTypes {
        release {
        debuggable false
        shrinkResources enableProguardInReleaseBuilds
        zipAlignEnabled enableProguardInReleaseBuilds
        minifyEnabled enableProguardInReleaseBuilds
        useProguard enableProguardInReleaseBuilds
        setProguardFiles([getDefaultProguardFile('proguard-android.txt'), 'proguard-rules.pro'])
     }
}
```

Remember to uncomment the below line in proguard-rules.pro file:

```
# -dontobfuscate
```

### iOS

For applications meant for iOS you could look at projects like [Objc-Obfuscator](https://github.com/FutureWorkshops/Objc-Obfuscator). This one seems to work a bit differently in that we need to specify obfuscation keyword for the strings we want to obfuscate. These specific strings undergo encryption and need to be decrypted for use. This ensues questions of key management (generation and storage) which need to be additionally considered. Hence, developer may need to. Be cautious when using this and other such modules for obfuscation.

For String Obfuscation:

```
__obfuscated NSString * const specialString = @"de764432bjod9";
```

Or if you want to integrate the library with your project at one go:

```
objc-obfuscator integrate myEncryptionKey myapp.xcodeproj
```

## Issues with Third Party Library Use

React Native inherits a lot of attributes from react and so does the fragile nature of its dependencies. A vulnerable third-party library could make a good quality application, vulnerable. In general, it is important to ensure that you are running the latest version of React-Native.

Check:

```
npm info react-native
```

Install Newer version:

```
npm install --save react-native@X.Y
```

For peer dependencies:

```
npm install --save react@R
```

Upgrading React native for major releases:

```
react-native upgrade
```

Although, it is a good idea to update your libraries from time to time, it can be easily missed out when release cycles are tight and delivery pressure is high(which is most often). Hence, it is suggested to use a dependency checker to catch vulnerable libraries as you build your code by adding it to your pipeline. For React Native, you can use the below tool:

`Retire.js`

Alternately you can use OWASP Dependency Check. If you have a SAST that also identifies vulnerable dependencies, you should go for it.

_Note: The idea was to understand the threats, solve those in the context of React Native and have a handy list of some common methods/packages that can help us prevent these issues. I have taken some information from other sources, hence please refer to the respective sources for further details._

Below are all my references and valuable resources in case you want to dive in further:

## References

- [React Native showcase](https://facebook.github.io/react-native/showcase.html)
- [Removing default permissions](https://facebook.github.io/react-native/docs/removing-default-permissions)
- [PermissionsAndroid](https://facebook.github.io/react-native/docs/permissionsandroid)
- [react-native-ssl-pinning](https://github.com/MaxToyberman/react-native-ssl-pinning)
- [OWASP Mobile Security Project](https://www.owasp.org/index.php/OWASP_Mobile_Security_Project#tab=Top_10_Mobile_Risks)
- [react-native-keychain](https://www.npmjs.com/package/react-native-keychain)
- [Apple Shared Web Credentials](https://developer.apple.com/documentation/security/shared_web_credentials)
- [react-native-is-device-rooted](https://www.npmjs.com/package/react-native-is-device-rooted)
- [react-native-obfuscating-transformer](https://www.npmjs.com/package/react-native-obfuscating-transformer)
- [React Native ProGuard rules](https://github.com/facebook/react-native/blob/master/ReactAndroid/proguard-rules.pro)
- [Android ProGuard guide](http://developer.android.com/guide/developing/tools/proguard.html)
- [AppAuth for Android](https://github.com/openid/AppAuth-Android)
- [Retire.js](https://retirejs.github.io/retire.js/)
