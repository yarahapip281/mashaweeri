import re

m = 'android/app/src/main/AndroidManifest.xml'
s = open(m).read()
perms = [
    '<uses-permission android:name="android.permission.INTERNET" />',
    '<uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />',
    '<uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />',
    '<uses-permission android:name="android.permission.WAKE_LOCK" />',
]
s = s.replace('<application', '\n    '.join(perms) + '\n    <application', 1)
open(m, 'w').write(s)

g = 'android/app/build.gradle'
s = open(g).read()
import re as _re
_v = int((_re.search(r'app\.v(\d+)\.js', open('index.html').read()) or [0, '0'])[1])
s = _re.sub(r'versionCode \d+', 'versionCode %d' % _v, s, count=1)
s = _re.sub(r'versionName "[^"]*"', 'versionName "1.%d"' % _v, s, count=1)
if 'signingConfigs' not in s:
    sign = """    signingConfigs {
        release {
            storeFile file("mashaweeri.jks")
            storePassword System.getenv("KS_PASS")
            keyAlias "mashaweeri"
            keyPassword System.getenv("KS_PASS")
        }
    }
"""
    s = s.replace('    buildTypes {', sign + '    buildTypes {', 1)
    s = re.sub(r'(buildTypes\s*\{\s*release\s*\{)', r'\1\n            signingConfig signingConfigs.release', s, count=1)
open(g, 'w').write(s)
print('signingConfigs:', s.count('signingConfigs'), '| wired:', 'signingConfig signingConfigs.release' in s, '| versionCode 53:', 'versionCode 53' in s)

st = 'android/app/src/main/res/values/strings.xml'
t = open(st).read()
t = re.sub(r'<string name="app_name">.*?</string>', '<string name="app_name">\u0645\u0634\u0627\u0648\u064a\u0631\u064a</string>', t)
t = re.sub(r'<string name="title_activity_main">.*?</string>', '<string name="title_activity_main">\u0645\u0634\u0627\u0648\u064a\u0631\u064a</string>', t)
open(st, 'w').write(t)
print('signingConfigs:', s.count('signingConfigs'), '| versionCode 53:', 'versionCode 53' in s)
