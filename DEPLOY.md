# DEPLOY.md — Travel Planner Django

## Visão Geral

Sistema CRUD em Django para gerenciar itinerários de viagem.

- **URL de acesso:** http://138.197.19.184:8000/admin/
- **Porta:** 8000
- **Serviço systemd:** `travel-planner.service`
- **Usuário systemd:** `clawdbot`
- **Banco de dados:** PostgreSQL nativo, DB `travel_planner`

---

## Credenciais de Acesso ao Admin

- **Usuário:** `admin`
- **Senha:** ver `ADMIN_PASSWORD` no arquivo `.env` (NÃO commitado)

---

## Rodar Localmente

```bash
cd ~/.openclaw/workspace/coding/travel-planner
source venv/bin/activate
python manage.py runserver
# Acesse: http://localhost:8000/admin/
```

---

## Deploy na VPS

### Estrutura
```
/home/clawdbot/.openclaw/workspace/coding/travel-planner/
├── config/         # Django project (settings, urls, wsgi)
├── viagens/        # App principal (models, admin)
├── staticfiles/    # Arquivos estáticos coletados
├── venv/           # Virtual environment
├── .env            # Variáveis de ambiente (NÃO commitado)
├── DEPLOY.md       # Este arquivo
└── manage.py
```

### Deploy inicial
```bash
cd ~/.openclaw/workspace/coding/travel-planner
source venv/bin/activate
pip install -r requirements.txt  # se existir
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl start travel-planner
```

### Atualizar código (após git pull)
```bash
cd ~/.openclaw/workspace/coding/travel-planner
source venv/bin/activate
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart travel-planner
```

---

## Gerenciar o Serviço systemd

```bash
# Status
sudo systemctl status travel-planner

# Iniciar
sudo systemctl start travel-planner

# Parar
sudo systemctl stop travel-planner

# Reiniciar
sudo systemctl restart travel-planner

# Ver logs em tempo real
sudo journalctl -u travel-planner -f
```

---

## Criar Superuser

```bash
cd ~/.openclaw/workspace/coding/travel-planner
source venv/bin/activate
python manage.py createsuperuser
```

Ou de forma não-interativa:
```bash
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
User.objects.create_superuser('admin', 'email@example.com', 'senha_segura')
"
```

---

## Banco de Dados

- **Host:** localhost:5432
- **Database:** `travel_planner`
- **User:** `andre` (SUPERUSER)
- **Conexão:** `postgresql://andre:***@localhost:5432/travel_planner`

Para conectar:
```bash
psql postgresql://andre:u+oVn9kpPEL5MvibJgQgCJj8gHEXAK50@localhost:5432/travel_planner
```

---

## Variáveis de Ambiente (.env)

```
SECRET_KEY=<django secret key>
DEBUG=False
DATABASE_URL=postgresql://andre:***@localhost:5432/travel_planner
ALLOWED_HOSTS=138.197.19.184,localhost,127.0.0.1
ADMIN_PASSWORD=<senha do admin>
```

---

## Arquivo systemd

**Localização:** `/etc/systemd/system/travel-planner.service`

```ini
[Unit]
Description=Travel Planner Django App
After=network.target postgresql.service

[Service]
Type=simple
User=clawdbot
WorkingDirectory=/home/clawdbot/.openclaw/workspace/coding/travel-planner
Environment="PATH=/home/clawdbot/.openclaw/workspace/coding/travel-planner/venv/bin"
EnvironmentFile=/home/clawdbot/.openclaw/workspace/coding/travel-planner/.env
ExecStart=/home/clawdbot/.openclaw/workspace/coding/travel-planner/venv/bin/gunicorn \
    config.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 2 \
    --timeout 60 \
    --access-logfile - \
    --error-logfile -
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

---

## ⚠️ O Que NUNCA Fazer

1. **NUNCA commitar o `.env`** — contém secrets, está no `.gitignore`
2. **NUNCA parar o PostgreSQL nativo** (`postgresql@16-main`) — é compartilhado com outros projetos
3. **NUNCA rodar em modo DEBUG=True em produção**
4. **NUNCA pushar direto na `main`** — sempre branch → PR → review
5. **NUNCA remover o banco `travel_planner` sem backup** — dados são perdidos permanentemente
6. **NUNCA expor a porta 5432 sem necessidade** — PostgreSQL só deve ser acessível localmente

---

## Troubleshooting

### Serviço não inicia
```bash
sudo journalctl -u travel-planner --no-pager -n 50
```

### Erro de banco de dados
```bash
# Verificar se PostgreSQL está rodando
systemctl status postgresql@16-main

# Testar conexão manual
psql postgresql://andre:u+oVn9kpPEL5MvibJgQgCJj8gHEXAK50@localhost:5432/travel_planner -c '\dt'
```

### Porta 8000 em uso
```bash
ss -tlnp | grep 8000
```
