# DevSecOps CI/CD & Hardened Containers Reference

![Security Pipeline](https://github.com/ytyre/Appsec/actions/workflows/security.yml/badge.svg)
![Stack](https://img.shields.io/badge/Stack-FastAPI%20%7C%20React%20%7C%20Docker-blue)
![AppSec](https://img.shields.io/badge/AppSec-Gitleaks%20%7C%20Semgrep%20%7C%20Trivy-green)

Эталонная архитектура **Shift-Left Security** и харденинга Docker-контейнеров для веб-приложений на стеке **Python (FastAPI)** и **TypeScript (React / Nginx)**. Репозиторий демонстрирует автоматизацию проверок безопасности в CI/CD без замедления разработки.

## Архитектура пайплайна

- **1. Gitleaks (Secret Scanning):** полный скан истории Git (`fetch-depth: 0`) на утечки API-ключей, токенов и паролей.
- **2. Semgrep (SAST):** статический анализ Python/FastAPI, TypeScript/React и Dockerfile с выгрузкой отчетов в формат **SARIF** во вкладку *GitHub Security*.
- **3. Trivy (SCA & Container Security):** аудит зависимостей и собранных runtime-образов (`CRITICAL` и `HIGH`) с фильтрацией неисправленных CVE (`ignore-unfixed: true`).

## Реализованные меры харденинга

- **Multi-stage сборка:** компиляторы (`build-essential`, `libpq-dev`) и сборочные зависимости Node.js остаются на этапе `builder` и не попадают в финальные образы.
- **Non-root контейнеры:** бэкенд запущен от системного пользователя `appuser` (`UID 10001`, `/usr/sbin/nologin`), фронтенд — на базе `nginx-unprivileged` (`UID 101`, порт `8080`).
- **Защита от Supply Chain атак:** установка пакетов через `npm ci --ignore-scripts` блокирует выполнение вредоносных `postinstall`-скриптов.
- **Изоляция контекста (`.dockerignore`):** исключение `.git`, `.env`, тестов и кэшей из слоев Docker-образа.
- **Security Headers в Nginx:** отключение `server_tokens`, заголовки `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy` и запрет доступа к скрытым файлам (`/.`).
