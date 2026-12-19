
package org.example.aihealthbot.controller;

import jakarta.servlet.http.HttpServletRequest;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.example.aihealthbot.dto.AuthResponse;
import org.example.aihealthbot.dto.LoginRequest;
import org.example.aihealthbot.dto.RegisterRequest;
import org.example.aihealthbot.entity.User;
import org.example.aihealthbot.service.AuthService;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.authentication.AuthenticationManager;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContext;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.web.context.HttpSessionSecurityContextRepository;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/auth")
@RequiredArgsConstructor
public class AuthController {

    private final AuthService authService;
    private final AuthenticationManager authenticationManager;

    @PostMapping("/register")
    public ResponseEntity<AuthResponse> register(
            @Valid @RequestBody RegisterRequest request) {

        User user = authService.registerUser(
                request.getName(),
                request.getEmail(),
                request.getPassword()
        );

        AuthResponse response = new AuthResponse(
                "Registration successful",
                user.getName(),
                user.getEmail(),
                false
        );

        return ResponseEntity.status(HttpStatus.CREATED).body(response);
    }

    @PostMapping("/login")
    public ResponseEntity<AuthResponse> login(
            @Valid @RequestBody LoginRequest request,
            HttpServletRequest httpRequest) {

        Authentication authentication =
                authenticationManager.authenticate(
                        new UsernamePasswordAuthenticationToken(
                                request.getEmail(),
                                request.getPassword()
                        )
                );

        SecurityContext context =
                SecurityContextHolder.createEmptyContext();

        context.setAuthentication(authentication);
        SecurityContextHolder.setContext(context);

        httpRequest.getSession(true).setAttribute(
                HttpSessionSecurityContextRepository
                        .SPRING_SECURITY_CONTEXT_KEY,
                context
        );

        User user = authService.getUserByEmail(authentication.getName());

        AuthResponse response = new AuthResponse(
                "Login successful",
                user.getName(),
                user.getEmail(),
                true
        );

        return ResponseEntity.ok(response);
    }

    @GetMapping("/check")
    public ResponseEntity<AuthResponse> checkLogin(
            Authentication authentication) {

        if (authentication == null ||
                !authentication.isAuthenticated()) {

            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).build();
        }

        User user = authService.getUserByEmail(authentication.getName());

        AuthResponse response = new AuthResponse(
                "User is logged in",
                user.getName(),
                user.getEmail(),
                true
        );

        return ResponseEntity.ok(response);
    }

    @PostMapping("/logout")
    public ResponseEntity<AuthResponse> logout(
            HttpServletRequest request) {

        if (request.getSession(false) != null) {
            request.getSession(false).invalidate();
        }

        SecurityContextHolder.clearContext();

        AuthResponse response = new AuthResponse(
                "Logout successful",
                null,
                null,
                false
        );

        return ResponseEntity.ok(response);
    }
}
