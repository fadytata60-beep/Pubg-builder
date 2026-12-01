[app]
title = شحن شدات ببجي
package.name = pubguc
package.domain = com.pubguc
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf
version = 1.0
requirements = python3==3.14.2,kivy,pyjnius,android,urllib3,arabic-reshaper,python-bidi
android.permissions = READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,INTERNET
android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.build_tools_version = 33.0.1
android.ndk = 25b
icon.filename = icon.png
