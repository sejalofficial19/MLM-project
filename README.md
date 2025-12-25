# MLM Downline Tree System

A Django-based Multi-Level Marketing (MLM) system with user registration, commission distribution, and downline tree visualization.

## Features

- **User Registration**: Complete registration system with referral codes
- **Commission Distribution**: Automatic 5-level commission distribution (25%, 18%, 12%, 7%, 3%)
- **Downline Tree**: Interactive tree visualization with navigation
- **Wallet System**: Track earnings and commission history
- **Admin Panel**: Django admin for system management
- **Responsive Design**: Bootstrap-based UI

## Setup Instructions

1. **Navigate to project directory**:
   ```bash
   cd mlm_project
   ```

2. **Install dependencies**:
   ```bash
   pip install django
   ```

3. **Setup database**:
   ```bash
   python setup_db.py
   ```

4. **Run the server**:
   ```bash
   python manage.py runserver
   ```

5. **Access the system**:
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/
   - Admin credentials: admin/admin123

## Usage

### User Registration
1. Click "Register" on the homepage
2. Fill in all required fields
3. Optionally enter a referral code
4. Select your tier (Rank 1: ₹1999, Rank 2: ₹2999, Rank 3: ₹5999)
5. Submit to create account and distribute commissions

### Commission System
- **Level 1**: 25% of registration amount
- **Level 2**: 18% of registration amount  
- **Level 3**: 12% of registration amount
- **Level 4**: 7% of registration amount
- **Level 5**: 3% of registration amount

### Downline Tree
- View your complete network structure
- Navigate to any user's tree (if you're their upline)
- Expand/collapse tree sections
- View network statistics

## Testing

Run the test script to verify system functionality:
```bash
python test_mlm.py
```

## Project Structure

```
mlm_project/
├── manage.py
├── setup_db.py
├── test_mlm.py
├── mlm_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/
│   ├── models.py      # UserProfile, Commission models
│   ├── views.py       # Registration, tree views
│   ├── forms.py       # Registration form
│   ├── admin.py       # Admin configuration
│   └── middleware.py  # Error handling
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── downline_tree.html
│   └── registration/
└── static/
    ├── css/style.css
    └── js/tree.js
```

## Key Models

### UserProfile
- Links to Django User
- Stores referral code, referrer relationship
- Tracks tier and wallet balance

### Commission  
- Records commission transactions
- Links from_user and to_user
- Stores amount and level

## Security Features

- CSRF protection
- User authentication
- Input validation
- Database transactions
- Access control for tree navigation

## Free Resources Used

- Django framework
- SQLite database
- Bootstrap CSS (CDN)
- No paid dependencies

---

**System Status**: Production Ready ✅
**Last Updated**: Phase 7 Complete