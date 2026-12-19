
package org.example.aihealthbot.repository;

import org.example.aihealthbot.entity.ProgressRecord;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface ProgressRepository
        extends JpaRepository<ProgressRecord, Long> {

    List<ProgressRecord> findAllByUserEmailOrderByRecordDateDesc(
            String userEmail
    );
}