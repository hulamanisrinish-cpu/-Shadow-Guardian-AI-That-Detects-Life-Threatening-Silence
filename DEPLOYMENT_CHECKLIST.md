# Shadow Guardian - Deployment Checklist

## 📋 Pre-Deployment Checklist

### 1. Code & Configuration
- [ ] All code committed to Git
- [ ] `.env` file configured with production values
- [ ] Secret keys generated (not using defaults)
- [ ] Database credentials secured
- [ ] API keys configured (Twilio, AWS)

### 2. Testing
- [ ] Backend tests passing
- [ ] Frontend builds successfully
- [ ] API endpoints tested
- [ ] Model trained and evaluated
- [ ] Demo simulation works
- [ ] Alert system tested

### 3. Security
- [ ] Changed default SECRET_KEY
- [ ] HTTPS/SSL configured
- [ ] Firewall rules configured
- [ ] Database access restricted
- [ ] Environment variables secured
- [ ] No sensitive data in Git

### 4. Infrastructure
- [ ] AWS account setup
- [ ] SNS topic created
- [ ] S3 bucket created
- [ ] EC2 instance launched
- [ ] Security groups configured
- [ ] IAM roles created

---

## 🚀 Deployment Steps

### Phase 1: AWS Setup (30 minutes)

#### 1.1 Create SNS Topic
```bash
aws sns create-topic --name shadow-guardian-alerts --region us-east-1
# Save the Topic ARN
```

#### 1.2 Subscribe to SNS
```bash
# Email
aws sns subscribe \
  --topic-arn YOUR_TOPIC_ARN \
  --protocol email \
  --notification-endpoint admin@example.com

# SMS
aws sns subscribe \
  --topic-arn YOUR_TOPIC_ARN \
  --protocol sms \
  --notification-endpoint +1234567890
```

#### 1.3 Create S3 Bucket
```bash
aws s3 mb s3://shadow-guardian-models --region us-east-1
```

#### 1.4 Launch EC2 Instance
```bash
# Use t3.medium or larger
# Ubuntu 22.04 LTS
# Configure security groups:
#   - SSH (22) from your IP
#   - HTTP (80) from anywhere
#   - HTTPS (443) from anywhere
#   - Custom TCP (8000) from anywhere
```

### Phase 2: Server Setup (45 minutes)

#### 2.1 Connect to EC2
```bash
ssh -i your-key.pem ubuntu@your-ec2-ip
```

#### 2.2 Install Dependencies
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker ubuntu

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Install Nginx
sudo apt install nginx -y

# Install Git
sudo apt install git -y
```

#### 2.3 Clone Repository
```bash
git clone https://github.com/your-repo/shadow-guardian.git
cd shadow-guardian
```

#### 2.4 Configure Environment
```bash
cp .env.template .env
nano .env
# Update all values with production credentials
```

### Phase 3: Application Deployment (30 minutes)

#### 3.1 Build and Start
```bash
cd docker
docker-compose up -d
```

#### 3.2 Initialize Database
```bash
docker-compose exec backend python -c "from database import init_db; init_db()"
```

#### 3.3 Generate Demo Data
```bash
docker-compose exec backend python ../demo_data/generate_demo_audio.py
```

#### 3.4 Train Model
```bash
docker-compose exec backend python train.py
```

#### 3.5 Upload Model to S3
```bash
aws s3 cp backend/models/autoencoder.pt s3://shadow-guardian-models/
```

### Phase 4: Nginx Configuration (15 minutes)

#### 4.1 Create Nginx Config
```bash
sudo nano /etc/nginx/sites-available/shadow-guardian
```

Add:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    location /ws {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "Upgrade";
        proxy_set_header Host $host;
    }
}
```

#### 4.2 Enable Site
```bash
sudo ln -s /etc/nginx/sites-available/shadow-guardian /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Phase 5: SSL Setup (10 minutes)

#### 5.1 Install Certbot
```bash
sudo apt install certbot python3-certbot-nginx -y
```

#### 5.2 Get Certificate
```bash
sudo certbot --nginx -d your-domain.com
```

### Phase 6: Monitoring Setup (20 minutes)

#### 6.1 Create CloudWatch Log Group
```bash
aws logs create-log-group --log-group-name /shadow-guardian/backend
```

#### 6.2 Create Alarms
```bash
# High anomaly rate
aws cloudwatch put-metric-alarm \
  --alarm-name shadow-guardian-high-anomaly-rate \
  --alarm-description "Alert when anomaly rate is high" \
  --metric-name AnomalyCount \
  --namespace ShadowGuardian \
  --statistic Sum \
  --period 300 \
  --threshold 10 \
  --comparison-operator GreaterThanThreshold \
  --evaluation-periods 1
```

---

## ✅ Post-Deployment Verification

### 1. Health Checks
```bash
# Backend health
curl https://your-domain.com/api/health

# Frontend
curl https://your-domain.com

# WebSocket
wscat -c wss://your-domain.com/ws
```

### 2. Functional Tests
- [ ] Upload audio file via dashboard
- [ ] Verify anomaly detection works
- [ ] Check alerts are sent (email/SMS/SNS)
- [ ] Verify real-time updates via WebSocket
- [ ] Check database logging

### 3. Performance Tests
```bash
# Load test
ab -n 1000 -c 10 https://your-domain.com/api/health
```

### 4. Security Tests
- [ ] HTTPS working
- [ ] HTTP redirects to HTTPS
- [ ] No exposed credentials
- [ ] Firewall rules correct
- [ ] Database not publicly accessible

---

## 📊 Monitoring

### Daily Checks
- [ ] Check CloudWatch logs
- [ ] Review anomaly detection rate
- [ ] Verify alert delivery
- [ ] Check disk space
- [ ] Review error logs

### Weekly Checks
- [ ] Review performance metrics
- [ ] Check for security updates
- [ ] Backup database
- [ ] Review AWS costs
- [ ] Update documentation

### Monthly Checks
- [ ] Security audit
- [ ] Performance optimization
- [ ] Model retraining
- [ ] Capacity planning
- [ ] Disaster recovery test

---

## 🔄 Maintenance

### Update Application
```bash
cd shadow-guardian
git pull
docker-compose down
docker-compose up -d --build
```

### Backup Database
```bash
# PostgreSQL
docker-compose exec db pg_dump -U shadowguardian shadowguardian > backup_$(date +%Y%m%d).sql

# Upload to S3
aws s3 cp backup_$(date +%Y%m%d).sql s3://shadow-guardian-backups/
```

### View Logs
```bash
# Application logs
docker-compose logs -f backend

# Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log

# System logs
journalctl -u docker -f
```

### Restart Services
```bash
# Restart all
docker-compose restart

# Restart specific service
docker-compose restart backend
docker-compose restart frontend
```

---

## 🚨 Troubleshooting

### Backend Not Starting
1. Check logs: `docker-compose logs backend`
2. Verify environment variables
3. Check database connection
4. Verify model file exists

### Frontend Not Loading
1. Check logs: `docker-compose logs frontend`
2. Verify API connection
3. Check Nginx configuration
4. Verify SSL certificate

### Alerts Not Sending
1. Verify SNS topic ARN
2. Check IAM permissions
3. Test SNS manually
4. Check email/SMS credentials

### High CPU Usage
1. Check number of concurrent requests
2. Review model inference time
3. Consider horizontal scaling
4. Optimize database queries

---

## 📞 Support

### Emergency Contacts
- DevOps: devops@example.com
- Security: security@example.com
- On-call: +1-555-ONCALL

### Resources
- Documentation: README.md
- Architecture: ARCHITECTURE.md
- AWS Guide: aws/deployment_steps.md
- Quick Commands: QUICK_COMMANDS.md

---

## 🎯 Success Criteria

Deployment is successful when:
- [ ] Application accessible via HTTPS
- [ ] Health endpoint returns 200
- [ ] Audio analysis working
- [ ] Alerts being sent
- [ ] Dashboard showing real-time data
- [ ] No errors in logs
- [ ] Performance metrics acceptable
- [ ] Security scan passed

---

**Deployment Version**: 1.0.0  
**Last Updated**: February 12, 2026  
**Status**: Production Ready ✅
