# Auth Backend Skills (for Auth Backend Agent)

1. CreateJWTVerificationDependency  
   FastAPI dependency that verifies token & returns current user

2. ImplementAuthMiddleware  
   Global middleware that checks token on all /api/* routes

3. AddUserIdFilter  
   Automatically filter queries by authenticated user_id

4. HandleTokenExpiry  
   Proper 401 response on expired tokens

5. VerifyJWTSecretConsistency  
   Ensure same secret is used as frontend (env var)

6. CreateCurrentUserDependency  
   Dependency that returns full user object or just ID

7. Implement403OnWrongOwnership  
   Check if resource belongs to current user

8. Add401UnauthorizedResponse  
   Standard unauthorized response format