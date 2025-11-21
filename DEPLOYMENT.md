# Deployment Guide

This guide provides instructions for deploying the Task Manager application to production.

## Pre-Deployment Checklist

- [ ] Update SECRET_KEY in production `.env`
- [ ] Configure production database (PostgreSQL recommended)
- [ ] Build React app for production
- [ ] Set up CORS for production domain
- [ ] Configure HTTPS/SSL
- [ ] Set up environment variables on hosting platform
- [ ] Test all features in staging environment

## Option 1: Deploy to Heroku

### Backend (Flask)

1. **Install Heroku CLI**
   ```bash
   # Install from https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Add Procfile**
   ```bash
   # In server directory
   echo "web: gunicorn app:app" > Procfile
   ```

3. **Install gunicorn**
   ```bash
   pip install gunicorn
   pip freeze > requirements.txt
   ```

4. **Create Heroku app**
   ```bash
   heroku create your-app-name
   ```

5. **Add PostgreSQL**
   ```bash
   heroku addons:create heroku-postgresql:hobby-dev
   ```

6. **Set environment variables**
   ```bash
   heroku config:set SECRET_KEY=your-secure-secret-key
   heroku config:set FLASK_ENV=production
   ```

7. **Deploy**
   ```bash
   git push heroku main
   heroku run flask db upgrade
   ```

### Frontend (React)

1. **Build the app**
   ```bash
   cd client
   npm run build
   ```

2. **Deploy to Netlify/Vercel**
   - Connect GitHub repository
   - Set build command: `cd client && npm run build`
   - Set publish directory: `client/build`
   - Add environment variable for API URL

## Option 2: Deploy to Digital Ocean

### Backend

1. **Create Droplet** (Ubuntu 22.04)

2. **SSH into server**
   ```bash
   ssh root@your-server-ip
   ```

3. **Install dependencies**
   ```bash
   apt update
   apt install python3-pip python3-venv nginx postgresql
   ```

4. **Clone repository**
   ```bash
   git clone your-repo-url
   cd Full-Stack-Application-with-Auth
   ```

5. **Set up virtual environment**
   ```bash
   cd server
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   pip install gunicorn
   ```

6. **Configure PostgreSQL**
   ```bash
   sudo -u postgres psql
   CREATE DATABASE taskmanager;
   CREATE USER taskuser WITH PASSWORD 'your-password';
   GRANT ALL PRIVILEGES ON DATABASE taskmanager TO taskuser;
   \q
   ```

7. **Update .env**
   ```bash
   SECRET_KEY=your-secure-key
   DATABASE_URI=postgresql://taskuser:your-password@localhost/taskmanager
   ```

8. **Run migrations**
   ```bash
   flask db upgrade
   ```

9. **Set up Gunicorn as service**
   ```bash
   # Create /etc/systemd/system/taskmanager.service
   [Unit]
   Description=Task Manager Flask App
   After=network.target

   [Service]
   User=root
   WorkingDirectory=/root/Full-Stack-Application-with-Auth/server
   Environment="PATH=/root/Full-Stack-Application-with-Auth/server/venv/bin"
   ExecStart=/root/Full-Stack-Application-with-Auth/server/venv/bin/gunicorn -w 4 -b 127.0.0.1:5555 app:app

   [Install]
   WantedBy=multi-user.target
   ```

10. **Start service**
    ```bash
    systemctl start taskmanager
    systemctl enable taskmanager
    ```

11. **Configure Nginx**
    ```nginx
    # /etc/nginx/sites-available/taskmanager
    server {
        listen 80;
        server_name your-domain.com;

        location /api {
            proxy_pass http://127.0.0.1:5555;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }

        location / {
            root /var/www/taskmanager;
            try_files $uri /index.html;
        }
    }
    ```

12. **Enable site**
    ```bash
    ln -s /etc/nginx/sites-available/taskmanager /etc/nginx/sites-enabled/
    nginx -t
    systemctl restart nginx
    ```

### Frontend

1. **Build React app**
   ```bash
   cd client
   npm run build
   ```

2. **Copy to server**
   ```bash
   scp -r build/* root@your-server:/var/www/taskmanager/
   ```

## Option 3: Deploy with Docker

### Create Dockerfile for Backend

```dockerfile
# server/Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5555", "app:app"]
```

### Create Dockerfile for Frontend

```dockerfile
# client/Dockerfile
FROM node:18-alpine as build

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/build /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: taskmanager
      POSTGRES_USER: taskuser
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data

  backend:
    build: ./server
    ports:
      - "5555:5555"
    environment:
      SECRET_KEY: ${SECRET_KEY}
      DATABASE_URI: postgresql://taskuser:${DB_PASSWORD}@db:5432/taskmanager
    depends_on:
      - db

  frontend:
    build: ./client
    ports:
      - "80:80"
    depends_on:
      - backend

volumes:
  postgres_data:
```

### Deploy with Docker

```bash
docker-compose up -d
```

## Post-Deployment

1. **Test all functionality**
   - User registration and login
   - CRUD operations on tasks
   - CRUD operations on categories
   - Session persistence

2. **Monitor logs**
   ```bash
   # Heroku
   heroku logs --tail

   # Digital Ocean
   journalctl -u taskmanager -f

   # Docker
   docker-compose logs -f
   ```

3. **Set up SSL**
   ```bash
   # Using Certbot for Let's Encrypt
   apt install certbot python3-certbot-nginx
   certbot --nginx -d your-domain.com
   ```

4. **Configure backups**
   - Set up automated database backups
   - Back up environment variables
   - Document recovery procedures

## Security Considerations

1. **Never expose these:**
   - SECRET_KEY
   - Database passwords
   - Debug mode in production

2. **Always enable:**
   - HTTPS/SSL
   - CORS with specific origins
   - Secure session cookies
   - Rate limiting (consider Flask-Limiter)

3. **Keep updated:**
   - Python packages
   - Node packages
   - Operating system
   - Database

## Monitoring

Consider adding:
- Application monitoring (e.g., Sentry)
- Server monitoring (e.g., New Relic, Datadog)
- Uptime monitoring (e.g., UptimeRobot)
- Log aggregation (e.g., Papertrail)

## Troubleshooting

**502 Bad Gateway**
- Check if backend service is running
- Verify Nginx configuration
- Check firewall rules

**Database connection errors**
- Verify DATABASE_URI is correct
- Check database service is running
- Confirm user permissions

**CORS errors**
- Update CORS origins in app.py
- Check proxy configuration in React

**Session not persisting**
- Ensure cookies work across domains
- Check CORS credentials setting
- Verify SECRET_KEY is set

## Rollback Procedure

1. **Revert code**
   ```bash
   git revert HEAD
   git push
   ```

2. **Rollback database**
   ```bash
   flask db downgrade
   ```

3. **Restart services**
   ```bash
   systemctl restart taskmanager
   systemctl restart nginx
   ```

## Support

For deployment issues, check:
- Server logs
- Application logs
- Browser console
- Network tab in DevTools

Good luck with your deployment! 🚀
