package org.example.aihealthbot.controller;

import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.example.aihealthbot.entity.ProgressRecord;
import org.example.aihealthbot.repository.ProgressRepository;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.*;

import java.time.LocalDate;
import java.util.List;

@RestController
@RequestMapping("/api/progress")
@RequiredArgsConstructor
public class ProgressController {

    private final ProgressRepository progressRepository;

    @PostMapping("/save")
    public ResponseEntity<ProgressRecord> saveProgress(
            @Valid @RequestBody ProgressRecord request,
            Authentication authentication) {

        ProgressRecord record = new ProgressRecord();

        // Always use the authenticated user's email.
        record.setUserEmail(authentication.getName());

        record.setRecordDate(
                request.getRecordDate() != null
                        ? request.getRecordDate()
                        : LocalDate.now()
        );

        record.setWaterIntake(request.getWaterIntake());
        record.setActivityMinutes(request.getActivityMinutes());
        record.setSleepHours(request.getSleepHours());
        record.setMood(request.getMood());

        return ResponseEntity.ok(
                progressRepository.save(record)
        );
    }

    @GetMapping("/my-records")
    public ResponseEntity<List<ProgressRecord>> getMyProgress(
            Authentication authentication) {

        List<ProgressRecord> records =
                progressRepository.findAllByUserEmailOrderByRecordDateDesc(
                        authentication.getName()
                );

        return ResponseEntity.ok(records);
    }
}