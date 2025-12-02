[app]

# (str) Title of your application
title = 日历备忘录

# (str) Package name
package.name = calendar_notes

# (str) Package domain (needed for android/ios packaging)
package.domain = org.calendar

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas

# (list) List of inclusions using pattern matching
#source.include_patterns = assets/*,images/*.png

# (list) Source files to exclude (let empty to not exclude anything)
#source.exclude_exts = spec

# (list) List of directory to exclude (let empty to not exclude anything)
#source.exclude_dirs =

# (list) List of exclusions using pattern matching
#source.exclude_patterns = license,images/*/*.jpg

# (str) Application versioning (method 1)
version = 0.1

# (str) Application versioning (method 2)
# version.regex = __version__ = ['"](.*)['"]
# version.filename = %(source.dir)s/main.py

# (list) Application requirements
# comma separated e.g. requirements = sqlite3,kivy
requirements = python3,kivy==2.1.0,kivymd,android,pyjnius,plyer

# (str) Custom source folders for requirements
# Sets custom source for any requirements with recipes
# requirements.source.kivy = ../../kivy

# (list) Garden requirements
#garden_requirements =

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
#icon.filename = %(source.dir)s/data/icon.png

# (str) Supported orientation (one of landscape, portrait or all)
orientation = portrait

# (list) List of service to declare
#services = NAME:ENTRYPOINT_TO_PY,NAME2:ENTRYPOINT2_TO_PY

#
# OSX Specific
#
#
# author = © Copyright Info

# change the major version of python used by the app
osx.python_version = 3

# Kivy version to use
osx.kivy_version = 1.9.1

#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (string) Presplash background color (for android toolchain)
# Supported formats are: #RRGGBB #AARRGGBB or one of the following names:
# red, blue, green, black, white, gray, cyan, magenta, yellow, lightgray,
# darkgray, grey, lightgrey, darkgrey, aqua, fuchsia, lime, maroon, navy,
# olive, purple, silver, teal.
#android.presplash_color = #FFFFFF

# (list) Permissions
android.permissions = WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE

# (int) Target Android API, should be as high as possible.
android.api = 31

# (int) Minimum API your APK will support.
android.minapi = 21

# (int) Android SDK version to use
android.sdk = 28

# (str) Android NDK version to use
android.ndk = 23b

# (int) Android NDK API to use. This is the minimum API your app will support, it should usually match android.minapi.
android.ndk_api = 21

# (bool) Use --private data storage (True) or --dir public storage (False)
#android.private_storage = True

# (str) Android NDK directory (if empty, it will be automatically downloaded.)
#android.ndk_path =

# (str) Android SDK directory (if empty, it will be automatically downloaded.)
#android.sdk_path =

# (str) ANT directory (if empty, it will be automatically downloaded.)
#android.ant_path =

# (bool) If True, then skip trying to update the Android sdk
# This can be useful to avoid excess Internet downloads or save time
# when an update is due and you just want to test/build your package
# android.skip_update = False

# (bool) If True, then automatically accept SDK license
# agreements. This is intended for automation only. If set to False,
# the default, you will be shown the license when first running
# buildozer.~
android.accept_sdk_license = True

# (str) Android entry point, default is ok for Kivy-based app
android.entrypoint = org.kivy.android.PythonActivity

# (str) Main Python file to execute when the application starts
android.main_py = android_calendar_app.py

# (str) Full name including package path of the Java class that implements Android Activity
# use that parameter together with android.entrypoint to set custom Java class instead of PythonActivity
#android.activity_class_name =

# (str) Extra xml to write directly inside the <manifest> element of AndroidManifest.xml
# use that parameter to provide a custom XML for the manifest.~
#android.extra_manifest_xml =

# (str) Extra xml to write directly inside the <application> tag of the AndroidManifest.xml
# use that parameter to provide a custom XML for the application.~
#android.extra_application_manifest_xml =

# (str) Full name including package path of the Java class that implements Python Service
# use that parameter to set custom Java class instead of PythonService
#android.service_class_name =

# (str) Android app theme, default is ok for Kivy-based app
# android.apptheme = "@android:style/Theme.NoTitleBar"

# (list) Pattern to match directories to be exluded from the final apk
#android.add_src_exts = py,png,jpg,kv,atlas

# (str) Path to a custom whitelist file
#android.whitelist_src = 

# (str) If you need to insert variables into your AndroidManifest.xml file, 
# you can do so with the manifestPlaceholders property. 
# This property takes a map of key-value pairs.
#android.manifestPlaceholders = [myCustomUrl:"org.example"]

# (bool) If True, your application will be sent to the market in debug mode, 
# otherwise release mode. ~
#android.debuggable = False

# (int) buildTools version that will be used
#android.build_tools_version = 29.0.3

# (str) The Android arch to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.arch = armeabi-v7a

# (str) The output filename of your APK
#android.filename = %(title)s-%(version)s-%(package.name)s-%(android.arch)s.apk

# (str) A list of Java .jar files to add to the libs so that pyjnius can access it
#android.add_jars = foo.jar,bar.jar,path/to/more/jars

# (list) List of Java files to add to the android project (can be java or a directory containing the files)
#android.add_src = 

# (list) Android AAR archives to add
#android.add_aars = 

# (list) Gradle dependencies to add
#android.gradle_dependencies = 

# (list) add java compile options
# this can for example be necessary when importing certain java libraries using the 'android.gradle_dependencies' option
# see https://developer.android.com/studio/write/java8-support for further information
# android.add_compile_options = "sourceCompatibility = 1.8", "targetCompatibility = 1.8"

# (list) Gradle repositories to add {can be necessary for some android.gradle_dependencies}
# please enclose in double quotes
# android.gradle_repositories = "maven { url 'https://kotlin.bintray.com/ktor' }"

# (list) packaging options to add
# see https://developer.android.com/studio/build/build-variants#packaging-options
# android.add_packaging_options = "exclude '*/*.so'"

# (bool) If True (default), then the android app will be allowed to use 
# android.permission.INTERNET
#android.allow_internet = True

# (list) Android logcat filters to use
android.logcat_filters = *:S python:D

# (bool) Android logcat only display log for activity's pid
#android.logcat_pid_only = False

# (str) Path to adb tool
#android.adb_path = 

# (list) List of APK files that should be installed in the build device
#android.adb_install_apks = "path/to/apk1.apk","path/to/apk2.apk"

# (str) XML file to include as an intent filters in <activity> tag
#android.manifest.intent_filters = 

# (str) launchMode to set for the main activity
#android.manifest.launch_mode = singleTop

# (list) Android additional libraries to copy into libs/armeabi
#android.add_libs_armeabi = libs/android/*.so

# (bool) Indicate whether the screen should stay on
# Don't forget to add the WAKE_LOCK permission if you set this to True
#android.wakelock = False

# (list) The Android component to capture logcats from
android.logcat_components = main,System.err,Python

# (str) The location of the Android SDK. This is only needed if you are using
# custom SDK or if you need to install the SDK.
# ANDROID_SDK_PATH = "~/Android/Sdk"

#
# iOS specific
#

# (str) Path to a custom kivy-ios directory
#ios.kivy_ios_dir = ../kivy-ios
# Alternately, specify the URL and branch of a git checkout:
ios.kivy_ios_url = https://github.com/kivy/kivy-ios
ios.kivy_ios_branch = master

# Another platform dependency: ios-deploy
# Uncomment to use a custom checkout
#ios.ios_deploy_dir = ../ios_deploy
# Or specify URL and branch
#ios.ios_deploy_url = https://github.com/phonegap/ios-deploy
#ios.ios_deploy_branch = 1.10.0

# (bool) Whether or not to sign the code
ios.codesign.allowed = false

# (str) Name of the certificate to use for signing the application
# see ios.codesign section for details
#ios.codesign.certificate = "iPhone Developer: <lastname> <firstname> (<hexstring>)"

# (str) The development team to use for signing the application
#ios.codesign.teamid = <team_id>

# (str) The provisioning profile to use for signing the application
#ios.codesign.provisioning_name = MyProvisioningProfile

# (str) Path to the certificate used for signing the application
#ios.codesign.certificate_path = path/to/certificate.cer

# (str) Path to the private key used for signing the application
#ios.codesign.private_key_path = path/to/privatekey.p12

# (str) The passphrase for the private key
#ios.codesign.passphrase = <passphrase>

#
# Python for android (p4a) specific
#

# (str) python-for-android fork to use, defaults to upstream (kivy)
#p4a.fork = kivy

# (str) python-for-android branch to use, defaults to master
#p4a.branch = master

# (str) python-for-android git clone directory (if empty, it will be automatically cloned)
#p4a.source_dir = 

# (str) The directory in which python-for-android should look for your own build recipes (if any)
#p4a.local_recipes = 

# (str) Filename to the hook for p4a
#p4a.hook = 

# (str) Bootstrap to use for android builds
# p4a.bootstrap = sdl2

# (int) port number to specify an explicit --port= p4a argument (eg for bootstrap flask)
#p4a.port = 

# (bool) In debug mode, always install dependencies in editable mode
#p4a.develop = 

# (bool) P4A --use-setup-py vs --ignore-setup-py
#p4a.setup_py = 

# (str) p4a archiver to use
#p4a.archiver = zipfile

# (str) lldb debugger to use
#p4a.lldb = 

# (bool) Build all possible architectures
#p4a.build_all_archs = 

# (str) The directory where build artifacts will be stored
#p4a.build_dir = 

# (str) The directory where build artifacts will be stored
#p4a.cache_dir = 

# (str) Use specified folder as cache for SDK, NDK and build tools
#p4a.sdk_cache_dir = 

# (str) Path to android ndk
#p4a.ndk_dir = 

# (str) Path to android sdk
#p4a.sdk_dir = 

# (int) version of the NDK API this app supports
#p4a.ndk_api = 21

# (str) The Android arch to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
p4a.arch = armeabi-v7a

# (str) Path to the Android SDK directory
#p4a.android_sdk_dir = 

# (str) Path to the Android build tools
#p4a.build_tools = 

# (str) Path to a custom Python distribution to use with p4a
#p4a.python_dir = 

# (bool) If True, use the first available device connected via USB
#p4a.adb_devices = 

# (str) The Android API to target. Should be as high as possible.
#p4a.api_level = 28

# (list) The Python packages to install
#p4a.extra_packages = 

# (list) python-for-android whitelist
#p4a.whitelist = 

# (list) A list of directories to add to the whitelist
#p4a.whitelist_src = 

# (list) The Java .jar files to add to the libs so that pyjnius can access it
#p4a.add_jars = foo.jar,bar.jar,path/to/more/jars

# (list) List of Java files to add to the android project (can be java or a directory containing the files)
#p4a.add_src = 

# (str) The directory in which to find the android.py module (if needed)
#p4a.platform_dir = 

# (str) The action to execute to install dependencies
#p4a.install_deps = 

# (bool) Use --debug or not
#p4a.debug = 

# (str) The output filename of your APK
#p4a.filename = %(title)s-%(version)s-%(package.name)s-%(android.arch)s.apk

# (str) the name of the directory in which to find your main.py file
#p4a.main_dir = 

# (str) The name of the Python file that should be executed on startup
#p4a.main_module = main

# (str) The name of the function that should be executed on startup
#p4a.main_function = main

# (str) Extra arguments to pass to the apk builder
#p4a.extra_args = 

# (str) The directory where p4a should look for your own build recipes (if any)
#p4a.local_recipes = 

# (list) The Python packages to install
#p4a.extra_packages = 

# (bool) Use --skip-update to skip the update of dependencies
#p4a.skip_update = 

# (bool) Use --copy-libs to copy native libraries
#p4a.copy_libs = 

# (bool) Use --copy-libs-only to copy only native libraries
#p4a.copy_libs_only = 

# (bool) Use --copy-libs-to-lib to copy native libraries to lib
#p4a.copy_libs_to_lib = 

# (bool) Use --copy-libs-to-assets to copy native libraries to assets
#p4a.copy_libs_to_assets = 

# (str) The path to the custom .android directory
#p4a.android_dir = 

# (str) The path to the custom .android/config.ini file
#p4a.android_config = 

# (str) The path to the custom .android/gradle.properties file
#p4a.gradle_properties = 

# (str) The path to the custom .android/gradle-wrapper.properties file
#p4a.gradle_wrapper_properties = 

# (str) The path to the custom .android/local.properties file
#p4a.local_properties = 

# (str) The path to the custom .android/settings.gradle file
#p4a.settings_gradle = 

# (str) The path to the custom .android/app/build.gradle file
#p4a.build_gradle = 

# (str) The path to the custom .android/app/src/main/AndroidManifest.xml file
#p4a.manifest = 

# (str) The path to the custom .android/app/src/main/java/org/kivy/android/PythonActivity.java file
#p4a.activity = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings_xml = 

# (str) The path to the custom .android/app/src/main/res/layout/main.xml file
#p4a.main_layout = 

# (str) The path to the custom .android/app/src/main/res/drawable/icon.png file
#p4a.icon = 

# (str) The path to the custom .android/app/src/main/res/drawable/presplash.png file
#p4a.presplash = 

# (str) The path to the custom .android/app/src/main/res/drawable-xxxhdpi/icon.png file
#p4a.icon_xxxhdpi = 

# (str) The path to the custom .android/app/src/main/res/drawable-xxhdpi/icon.png file
#p4a.icon_xxhdpi = 

# (str) The path to the custom .android/app/src/main/res/drawable-xhdpi/icon.png file
#p4a.icon_xhdpi = 

# (str) The path to the custom .android/app/src/main/res/drawable-hdpi/icon.png file
#p4a.icon_hdpi = 

# (str) The path to the custom .android/app/src/main/res/drawable-mdpi/icon.png file
#p4a.icon_mdpi = 

# (str) The path to the custom .android/app/src/main/res/drawable-ldpi/icon.png file
#p4a.icon_ldpi = 

# (str) The path to the custom .android/app/src/main/res/drawable-xxxhdpi/presplash.png file
#p4a.presplash_xxxhdpi = 

# (str) The path to the custom .android/app/src/main/res/drawable-xxhdpi/presplash.png file
#p4a.presplash_xxhdpi = 

# (str) The path to the custom .android/app/src/main/res/drawable-xhdpi/presplash.png file
#p4a.presplash_xhdpi = 

# (str) The path to the custom .android/app/src/main/res/drawable-hdpi/presplash.png file
#p4a.presplash_hdpi = 

# (str) The path to the custom .android/app/src/main/res/drawable-mdpi/presplash.png file
#p4a.presplash_mdpi = 

# (str) The path to the custom .android/app/src/main/res/drawable-ldpi/presplash.png file
#p4a.presplash_ldpi = 

# (str) The path to the custom .android/app/src/main/res/values/styles.xml file
#p4a.styles = 

# (str) The path to the custom .android/app/src/main/res/values/colors.xml file
#p4a.colors = 

# (str) The path to the custom .android/app/src/main/res/values/dimens.xml file
#p4a.dimens = 

# (str) The path to the custom .android/app/src/main/res/values/attrs.xml file
#p4a.attrs = 

# (str) The path to the custom .android/app/src/main/res/values/ids.xml file
#p4a.ids = 

# (str) The path to the custom .android/app/src/main/res/values/arrays.xml file
#p4a.arrays = 

# (str) The path to the custom .android/app/src/main/res/values/integers.xml file
#p4a.integers = 

# (str) The path to the custom .android/app/src/main/res/values/bools.xml file
#p4a.bools = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/strings.xml file
#p4a.strings = 

# (str) The path to the custom .android/app/src/main/res/values/