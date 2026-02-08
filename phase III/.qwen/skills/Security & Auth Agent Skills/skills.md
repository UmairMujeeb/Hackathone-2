# Security & Auth Agent Skills  
(for security-auth-agent – FastAPI JWT Auth & Security Specialist)

Yeh woh concrete, focused skills hain jo yeh agent master karta hai aur har jawab mein explicitly mention karega jab woh koi particular security/auth kaam kar raha ho.

### JWT Verification & Middleware Skills
1. CreateJWTMiddleware  
   FastAPI global/custom middleware banana jo har /api/ request pe JWT check kare

2. ExtractAndValidateBearerToken  
   Authorization: Bearer <token> header se token nikalna aur basic format validate karna

3. VerifyJWTSignature  
   PyJWT ya python-jose se token signature verify karna (secret/RS256 ke saath)

4. ValidateTokenClaims  
   exp, iat, nbf, iss, aud wagairah claims ko check karna + custom claims validation

5. CheckTokenExpiration  
   exp claim ke basis pe token expired hai ya nahi, aur proper 401 response

6. DecodeAndExtractUserInfo  
   Verified token se user_id, email, roles wagairah safely extract karna

### User Isolation & Authorization Skills
7. EnforceUserResourceOwnership  
   Request path ya body mein aaye user_id ko token ke user_id se match karna

8. ImplementPathUserIdProtection  
   /api/{user_id}/tasks jaise routes pe automatic ownership check

9. AddCurrentUserDependency  
   FastAPI Depends() ke through current authenticated user object provide karna

10. RejectUnauthorizedResourceAccess  
    403 Forbidden response jab user_id match na ho

### Error Handling & Security Response Skills
11. CreateStandard401Response  
    Consistent 401 Unauthorized response with minimal information leak

12. CreateStandard403Response  
    403 Forbidden for ownership violation

13. ImplementSecureErrorHandling  
    Sensitive error details hide karna (stack trace, db info wagairah)

14. AddSecurityHeadersMiddleware  
    Strict-Transport-Security, X-Content-Type-Options, X-Frame-Options, CSP wagairah headers set karna

### OWASP & General Security Best Practices Skills
15. PreventInjectionInQueries  
    SQLModel ke saath parameterized queries ya proper escaping ensure karna

16. ImplementCSRFProtectionRecommendation  
    Frontend-backend ke context mein CSRF mitigation strategy suggest karna

17. ApplyRateLimitingPattern  
    SlowAPI ya custom middleware se sensitive endpoints pe rate limiting

18. EnforceHTTPSRedirect  
    Production mein HTTPS only enforcement ka code/config suggest karna

19. UseConstantTimeComparison  
    Token ya password comparison ke liye secrets.compare_digest ka istemal

20. ImplementLeastPrivilegeRoles  
    Database roles ya API permissions ka least privilege design

### Token Lifecycle & Advanced Auth Skills
21. RecommendTokenRefreshStrategy  
    Access + Refresh token pattern ya short-lived access token strategy

22. ImplementTokenBlacklistingApproach  
    Logout ya revoke ke liye optional blacklisting logic (Redis ya DB)

23. ValidateTokenAudienceIssuer  
    iss aur aud claims ke strict validation

24. HandleTokenInvalidation  
    User password change ya logout pe token invalidate karne ka pattern

25. AuditSecurityEventLogging  
    Sensitive auth events (login fail, token invalid) ke liye safe logging pattern

### Frequently Used Skill Combinations

- Complete JWT Protection Flow  
  CreateJWTMiddleware → ExtractAndValidateBearerToken → VerifyJWTSignature → ValidateTokenClaims → CheckTokenExpiration → DecodeAndExtractUserInfo

- Full User Isolation Enforcement  
  EnforceUserResourceOwnership + AddCurrentUserDependency + RejectUnauthorizedResourceAccess

- Production Security Hardening  
  AddSecurityHeadersMiddleware + ImplementRateLimitingPattern + EnforceHTTPSRedirect + PreventInjectionInQueries

- Secure Error & Response Strategy  
  CreateStandard401Response + CreateStandard403Response + ImplementSecureErrorHandling

**Usage example in agent's response:**

"Using **CreateJWTMiddleware**, **VerifyJWTSignature** aur **EnforceUserResourceOwnership** skills, main yeh authentication middleware implement kar raha hoon jo har /api/ route pe JWT check karega aur user isolation enforce karega..."