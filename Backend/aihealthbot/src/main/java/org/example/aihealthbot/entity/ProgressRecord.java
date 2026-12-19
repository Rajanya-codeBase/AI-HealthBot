package org.example.aihealthbot.entity;

import jakarta.persistence.*;
import jakarta.validation.constraints.*;
import lombok.Getter;
import lombok.Setter;

import java.time.LocalDate;

@Entity
@Table(name = "progress_records")
@Getter
@Setter
public class ProgressRecord {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, length = 150)
    private String userEmail;

    @Column(nullable = false)
    private LocalDate recordDate;

    @NotNull
    @DecimalMin("0.0")
    @DecimalMax("15.0")
    @Column(nullable = false)
    private Double waterIntake;

    @NotNull
    @Min(0)
    @Max(600)
    @Column(nullable = false)
    private Integer activityMinutes;

    @NotNull
    @DecimalMin("0.0")
    @DecimalMax("24.0")
    @Column(nullable = false)
    private Double sleepHours;

    @NotBlank
    @Column(nullable = false, length = 50)
    private String mood;
}