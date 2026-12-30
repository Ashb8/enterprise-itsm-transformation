-- Synthetic analytics for Enterprise ITSM portfolio case study
-- All data is illustrative.

-- 0) Data quality: resolved timestamps earlier than creation, or missing/invalid values
SELECT ticket_id, created_at, resolved_at
FROM tickets
WHERE status = 'Resolved'
  AND (JULIANDAY(created_at) IS NULL OR JULIANDAY(resolved_at) IS NULL
       OR JULIANDAY(resolved_at) < JULIANDAY(created_at));

-- 1) Mean resolution hours by category (valid resolved records only)
SELECT
  category,
  ROUND(AVG(JULIANDAY(resolved_at) - JULIANDAY(created_at)) * 24, 1) AS mean_resolution_hours,
  COUNT(*) AS ticket_count
FROM tickets
WHERE status = 'Resolved'
  AND JULIANDAY(resolved_at) >= JULIANDAY(created_at)
GROUP BY category
ORDER BY mean_resolution_hours DESC;

-- 2) SLA compliance
SELECT
  ROUND(100.0 * SUM(CASE WHEN resolved_at <= sla_due_at THEN 1 ELSE 0 END) / COUNT(*), 1)
    AS sla_compliance_pct
FROM tickets
WHERE status = 'Resolved'
  AND JULIANDAY(resolved_at) >= JULIANDAY(created_at)
  AND JULIANDAY(sla_due_at) IS NOT NULL;

-- 3) Automation success among eligible requests
SELECT
  ROUND(100.0 * SUM(CASE WHEN eligible_for_automation = 1 AND fulfilment_mode = 'auto' AND auto_success = 1 THEN 1 ELSE 0 END)
    / NULLIF(SUM(CASE WHEN eligible_for_automation = 1 THEN 1 ELSE 0 END), 0), 1)
    AS automation_success_pct
FROM tickets;

-- 4) Approval wait contribution
SELECT
  category,
  ROUND(AVG(approval_wait_hours), 1) AS avg_approval_wait_hours
FROM tickets
WHERE approval_required = 1
GROUP BY category
ORDER BY avg_approval_wait_hours DESC;
