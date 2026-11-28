[app]
title = LunearLocker
package.name = lunearlocker
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0

# Автоматическое принятие лицензий
android.accept_sdk_license = True
# Указываем версию build-tools, чтобы не качать 37-ю (где ломается Aidl)
android.build_tools_version = 34.0.0

# Разрешения
android.permissions = INTERNET

# Настройки экрана
orientation = portrait
fullscreen = 1

# Библиотеки
requirements = python3,kivy
