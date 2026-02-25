# EdTech Enrollment Automation POC

A proof-of-concept for automating the student enrollment journey using FastAPI, HubSpot, and Resend.

## Features

- **Student Inquiry Management**: Capture student inquiries via REST API
- **HubSpot Integration**: Auto-sync contacts and create enrollment deals
- **Email Automation**: Send confirmation emails via Resend
- **Communication Logging**: Track all email delivery
- **Payment Ready**: Infrastructure for Stripe integration (Day 3)

## Tech Stack

- FastAPI 0.104.1
- SQLAlchemy 2.0 with SQLite
- Pydantic 2.4 for validation
- Resend for email service
- HubSpot API
- Python 3.11

## Project Structure
```
enrollment-poc/
├── app/
│   ├── models/          # Database models
│   ├── schemas/         # Pydantic schemas
│   ├── repositories/    # Data access layer
│   ├── services/        # Business logic (Email, HubSpot)
│   ├── routers/         # API endpoints
│   ├── main.py          # FastAPI app
│   ├── config.py        # Settings
│   └── database.py      # Database setup
├── tests/               # Test files
├── requirements.txt     # Dependencies
├── .env.example         # Environment variables template
└── enrollment.db        # SQLite database
```

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/enrollment-automation-poc.git
cd enrollment-automation-poc
```

### 2. Create virtual environment
```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies
```powershell
pip install -r requirements.txt
```

### 4. Setup environment variables
```powershell
cp .env.example .env
```

Then edit `.env` with your API keys:
- `RESEND_API_KEY` - From https://resend.com
- `HUBSPOT_API_KEY` - From https://hubspot.com
- `FROM_EMAIL` - Your email address

### 5. Run the application
```powershell
python -m uvicorn app.main:app --reload
```

Visit: http://localhost:8000/docs

## API Endpoints

### Submit Inquiry
```
POST /api/inquiries/submit
```

Request:
```json
{
  "email": "student@example.com",
  "name": "John Doe",
  "phone": "1234567890",
  "course_id": "PYTHON101",
  "course_name": "Python Basics"
}
```

Response:
```json
{
  "id": 1,
  "student_id": 1,
  "course_id": "PYTHON101",
  "course_name": "Python Basics",
  "status": "new",
  "created_at": "2026-02-25T10:30:00"
}
```

### Get Inquiry
```
GET /api/inquiries/{inquiry_id}
```

### Health Check
```
GET /health
```

## Workflow

1. **Student submits inquiry** → POST /api/inquiries/submit
2. **Student record created** in database
3. **Contact auto-synced** to HubSpot
4. **Deal created** in HubSpot sales pipeline
5. **Confirmation email sent** via Resend
6. **Communication logged** in database

## Current Features
- Resend email integration
- HubSpot contact sync
- HubSpot deal creation
- Communication logging


## Database

SQLite database with tables:
- `students` - Student information
- `inquiries` - Inquiry records
- `payments` - Payment tracking
- `enrollments` - Enrollment records
- `communication_logs` - Email delivery tracking

## Testing

### View database
```powershell
# Using DB Browser for SQLite
Download from: https://sqlitebrowser.org/dl/
Open: enrollment.db
```

### Test inquiry submission
```powershell
# Via Swagger UI
http://localhost:8000/docs

# Or curl
curl -X POST http://localhost:8000/api/inquiries/submit `
  -H "Content-Type: application/json" `
  -d '{
    "email": "test@example.com",
    "name": "Test User",
    "phone": "1234567890",
    "course_id": "TEST",
    "course_name": "Test Course"
  }'
```

## Environment Variables

See `.env.example` for all required variables:
- `DATABASE_URL` - SQLite connection string
- `RESEND_API_KEY` - Resend email API key
- `HUBSPOT_API_KEY` - HubSpot private app token
- `FROM_EMAIL` - Sender email address
- `FRONTEND_URL` - Frontend URL for redirects

## Error Handling

The system includes comprehensive error handling:
- API validation errors (400)
- Not found errors (404)
- Service integration errors (logged)
- Email delivery failures (logged)

## Future Enhancements

- [ ] Stripe payment integration
- [ ] WhatsApp/SMS notifications
- [ ] Advanced workflow automation
- [ ] Analytics dashboard
- [ ] Student portal
- [ ] Authentication & authorization
- [ ] Rate limiting
- [ ] API documentation

## Contributing

This is a POC. Feel free to fork and enhance!

## License

MIT

## Author

Faris Muhammed

## Contact

For questions or feedback, reach out via GitHub issues.