# Chakra8 - Backend Integration Contracts

## API Endpoints to Implement

### 1. User Management
```
POST /api/users/register
- Register new user
- Input: { name, email, college, year }
- Output: { success: boolean, user: User, message: string }

GET /api/users
- Get all registered users (admin)
- Output: { users: User[] }

GET /api/users/:id
- Get specific user
- Output: { user: User }
```

### 2. Module Data
```
GET /api/modules
- Get all 8 modules with their details
- Output: { modules: Module[] }

GET /api/modules/:id
- Get specific module
- Output: { module: Module }

POST /api/modules/:id/track
- Track user engagement with module
- Input: { userId: string, action: string, timestamp: Date }
- Output: { success: boolean }
```

### 3. Analytics & Tracking
```
POST /api/analytics/page-view
- Track page visits
- Input: { page: string, timestamp: Date, userAgent?: string }

GET /api/analytics/stats
- Get platform statistics
- Output: { totalUsers: number, moduleViews: object, registrations: object }
```

## Database Models

### User Model
```javascript
{
  _id: ObjectId,
  name: String (required),
  email: String (required, unique),
  college: String (required),
  year: String (required),
  registeredAt: Date (default: now),
  isActive: Boolean (default: true),
  moduleProgress: [{
    moduleId: Number,
    viewedAt: Date,
    engagementScore: Number
  }]
}
```

### Module Model (Static Data)
```javascript
{
  id: Number (1-8),
  title: String,
  subtitle: String,
  icon: String,
  description: String,
  color: String,
  category: String,
  features: [String],
  isActive: Boolean (default: true)
}
```

### Analytics Model
```javascript
{
  _id: ObjectId,
  eventType: String, // 'page_view', 'registration', 'module_click'
  page: String,
  userId: ObjectId (optional),
  moduleId: Number (optional),
  metadata: Object,
  timestamp: Date (default: now),
  userAgent: String,
  ipAddress: String
}
```

## Mock Data to Replace

### Frontend (mockData.js)
- `heroContent` → Static content (keep as is)
- `modules` → GET /api/modules
- `closingContent` → Static content (keep as is)
- `mockUsers` → GET /api/users
- `mockRegistration()` → POST /api/users/register

### Integration Points
1. **RegistrationModal.jsx**: Replace mockRegistration with API call
2. **ModulesShowcase.jsx**: Fetch modules from API
3. **SpiralNavigation.jsx**: Add module tracking on click
4. **App.js**: Add analytics tracking for page views

## Backend Implementation Plan

### Phase 1: Core Setup
- MongoDB connection and models
- Basic CRUD endpoints for users
- Module data seeding
- Error handling middleware

### Phase 2: Enhanced Features
- User analytics tracking
- Module engagement tracking
- Input validation & sanitization
- Rate limiting

### Phase 3: Integration
- Replace frontend mock calls
- Add loading states
- Error handling in UI
- Success/failure feedback

## Environment Variables Needed
```
MONGO_URL=mongodb://localhost:27017/chakra8
DB_NAME=chakra8
JWT_SECRET=your-jwt-secret-key
NODE_ENV=development
PORT=8001
```

## API Response Formats

### Success Response
```javascript
{
  success: true,
  data: any,
  message?: string
}
```

### Error Response
```javascript
{
  success: false,
  error: string,
  code: number
}
```

## Frontend Integration Changes

### 1. Create API Service Layer
- `/src/services/api.js` - Centralized API calls
- Error handling and retry logic
- Loading state management

### 2. Replace Mock Functions
- Registration: Use actual POST /api/users/register
- Module loading: Use GET /api/modules
- Add analytics tracking throughout app

### 3. Add Loading States
- Registration form loading
- Module cards loading skeleton
- Error boundaries for failed API calls

## Testing Requirements

### Backend Testing
- User registration validation
- Duplicate email handling
- Module data integrity
- API response formats

### Frontend Integration Testing
- Registration flow end-to-end
- Module data loading
- Error handling scenarios
- Analytics tracking verification

## Security Considerations
- Email validation and sanitization
- Rate limiting for registration
- Input validation for all endpoints
- CORS configuration
- Basic auth for admin endpoints