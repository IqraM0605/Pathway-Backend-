# Resend OTP Configuration — Complete Setup ✅

## Issues Found & Fixed

### 1. ✅ Missing Resend Package
**Issue**: `resend` was installed but not in `requirements.txt`  
**Fix**: Added `resend>=0.15.0` to [requirements.txt](requirements.txt)

### 2. ✅ No OTP Expiry Enforcement
**Issue**: `otp_expire_minutes: int = 15` was defined but never used  
**Fix**: 
- Added `verification_code_created` and `reset_code_created` timestamp fields to User model
- Added `is_otp_expired()` validation function in auth routes
- Updated all OTP endpoints to:
  - Store OTP creation timestamp
  - Validate expiry on verification
  - Return proper error messages for expired codes

### 3. ✅ Added Resend SDK Support
**Issue**: Only using SMTP, missing Resend SDK benefits  
**Fix**: 
- Rewrote email service with Resend API support
- Implemented fallback chain: **Resend → SMTP → Dev Mode**
- Added `RESEND_API_KEY` configuration to `.env`

### 4. ✅ Missing OTP Timestamp Tracking
**Issue**: No way to enforce expiry  
**Fix**: Database migrations now required (see below)

### 5. ✅ Secure Credential Management
**Issue**: `SMTP_FROM` had no default  
**Fix**: Set default to `noreply@globalpathways.ai`

---

## Configuration Summary

### Current Setup

```
Email Service Chain:
┌─ RESEND API (if RESEND_API_KEY set)
├─ SMTP Fallback (if SMTP_HOST set)
└─ Dev Mode (print to console)
```

### Environment Variables Required

#### Option A: Use Resend API (Recommended) ⭐
```env
RESEND_API_KEY=re_xxxxxxxxxxxxxxxxxxxxxxxxxxxx
SMTP_FROM=noreply@globalpathways.ai
```

#### Option B: Use Resend SMTP
```env
SMTP_HOST=smtp.resend.com
SMTP_PORT=465
SMTP_USER=resend
SMTP_PASS=re_xxxxxxxxxxxxxxxxxxxxxxxxxxxx
SMTP_FROM=noreply@globalpathways.ai
```

#### Option C: Use Standard SMTP (Gmail, SendGrid, etc.)
```env
SMTP_HOST=smtp.gmail.com
SMTP_PORT=465
SMTP_USER=your-email@gmail.com
SMTP_PASS=your-app-password
SMTP_FROM=noreply@globalpathways.ai
```

---

## Database Migration Required ⚠️

The User model now includes OTP timestamp fields. You need to create a migration:

```sql
-- Add timestamp columns to users table
ALTER TABLE users 
ADD COLUMN verification_code_created TIMESTAMP WITH TIME ZONE,
ADD COLUMN reset_code_created TIMESTAMP WITH TIME ZONE;
```

Or using SQLAlchemy migration:
```bash
alembic revision --autogenerate -m "Add OTP timestamp tracking"
alembic upgrade head
```

---

## Updated Code Files

### 1. [app/services/email_service.py](app/services/email_service.py)
- ✅ Resend SDK integration with error handling
- ✅ SMTP fallback support
- ✅ Dev mode console output
- ✅ Email templates remain unchanged

### 2. [app/routers/auth.py](app/routers/auth.py)
- ✅ OTP generation with timestamp tracking
- ✅ OTP expiry validation (15 minutes by default)
- ✅ Better error messages
- ✅ Clean up expired codes after verification

### 3. [app/models/user.py](app/models/user.py)
- ✅ Added `verification_code_created` field
- ✅ Added `reset_code_created` field

### 4. [app/core/config.py](app/core/config.py)
- ✅ Added `resend_api_key` setting
- ✅ Default `smtp_from` value

---

## OTP Flow Validation

### Signup → Email Verification
```
POST /auth/signup → Generate OTP → Send email → Store with timestamp
POST /auth/verify-email → Check code → Validate expiry → Mark verified
```

### Password Reset
```
POST /auth/forgot-password → Generate OTP → Send email → Store with timestamp
POST /auth/reset-password → Validate code → Check expiry → Update password
```

---

## Testing Your Setup

### Test 1: Dev Mode (No Email Service)
```bash
# Keep RESEND_API_KEY and SMTP_HOST empty
# OTPs will print to console
```

### Test 2: Resend API
```bash
# Set RESEND_API_KEY in .env
curl -X POST http://localhost:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"TestPass123","first_name":"Test"}'
```

### Test 3: SMTP Fallback
```bash
# Unset RESEND_API_KEY, set SMTP_* variables
# Should use Resend SMTP credentials
```

### Verify OTP Expiry
```bash
# Send OTP, wait 15+ minutes, try to verify
# Should get: "Verification code has expired. Please request a new one."
```

---

## Next Steps

1. **Update `.env`**: Add your Resend API key or SMTP credentials
2. **Run Database Migration**: Add timestamp columns to users table
3. **Test Email Service**: 
   ```bash
   cd backend
   pip install -r requirements.txt
   python test_imports.py
   ```
4. **Deploy & Monitor**: Check Resend dashboard for delivery status

---

## Security Notes

- ✅ OTPs expire after 15 minutes (configurable in `config.py`)
- ✅ OTPs are 6-digit random codes
- ✅ Expired codes are cleared from database after verification
- ✅ Email enumeration attack prevented in `/forgot-password`
- ⚠️ Keep `RESEND_API_KEY` and `SMTP_PASS` out of version control
- ⚠️ Use environment-specific `.env` files in production

---

## Resend SDK Documentation

- **Website**: https://resend.com
- **Python SDK**: https://github.com/resendlabs/resend-python
- **API Docs**: https://resend.com/docs
- **Get API Key**: https://resend.com/api-keys
