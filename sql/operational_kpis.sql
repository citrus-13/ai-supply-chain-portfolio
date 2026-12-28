-- Each row is one synthetic shipment. No real company or customer data.
SELECT region, partner, COUNT(*) AS shipments,
       SUM(actual_late) AS observed_late,
       ROUND(100.0 * AVG(actual_late), 2) AS observed_late_pct,
       SUM(missing_first_scan) AS missing_scan,
       ROUND(AVG(last_event_age_hours), 1) AS avg_last_event_age_hours
FROM shipments
GROUP BY region, partner
ORDER BY observed_late_pct DESC, region, partner;
