-- 1. Is this sign-in normal for this person? Compare it with the week before.
SELECT ip, country, client, mfa, COUNT(*) AS times, MIN(time) AS first_seen
FROM signins WHERE user = 'm.hale' AND result = 'success'
GROUP BY ip, country, client, mfa ORDER BY first_seen;

-- 2. Who else did the same address try, and did it get in anywhere else?
SELECT result, COUNT(DISTINCT user) AS accounts, MIN(time) AS first, MAX(time) AS last
FROM signins WHERE ip = '198.51.100.24' GROUP BY result ORDER BY result;

-- 3. Which successful sign-ins had no MFA?
SELECT time, user, ip, client FROM signins
WHERE result = 'success' AND mfa = 'no' ORDER BY time;

-- 4. What was changed on the account from addresses that skipped MFA?
SELECT time, ip, action, detail FROM audit
WHERE ip IN (SELECT ip FROM signins WHERE result = 'success' AND mfa = 'no') ORDER BY time;

-- 5. Did the second address touch anyone else?
SELECT COUNT(DISTINCT user) AS accounts FROM signins WHERE ip = '203.0.113.80';
