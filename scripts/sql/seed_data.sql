-- seed_data.sql
-- Realistic sample data for RPA Operations Agent

BEGIN;

-- VM Status (8 bot runner VMs across East/West regions)
INSERT INTO vm_status (vm_name, region, status, cpu_usage, memory_usage, pad_version, last_heartbeat) VALUES
('VM-East-01', 'East', 'Online',    22.50, 45.30, '2.65.145.26040', NOW() - INTERVAL '2 minutes'),
('VM-East-02', 'East', 'Online',    38.10, 62.80, '2.65.145.26040', NOW() - INTERVAL '1 minute'),
('VM-East-03', 'East', 'Offline',   0.00,  0.00,  '2.60.100.24312', NOW() - INTERVAL '45 minutes'),
('VM-East-04', 'East', 'Online',    55.20, 71.40, '2.65.145.26040', NOW() - INTERVAL '3 minutes'),
('VM-West-01', 'West', 'Online',    18.70, 40.10, '2.65.145.26040', NOW() - INTERVAL '1 minute'),
('VM-West-02', 'West', 'Maintenance', 0.00, 0.00, '2.60.100.24312', NOW() - INTERVAL '120 minutes'),
('VM-West-03', 'West', 'Online',    42.30, 58.90, '2.65.145.26040', NOW() - INTERVAL '2 minutes'),
('VM-West-04', 'West', 'Online',    31.60, 52.70, '2.65.145.26040', NOW() - INTERVAL '4 minutes');

-- Bot Runs (30 records across last 7 days)
INSERT INTO bot_runs (bot_name, machine_name, status, environment, start_time, end_time, error_message) VALUES
-- Today: mix of statuses
('Cargo_12503_NE-Ratings',       'VM-East-01', 'Succeeded', 'Prod',    NOW() - INTERVAL '2 hours',   NOW() - INTERVAL '1 hour 45 minutes', NULL),
('USPS_OPandClaims_Bulk_Upload', 'VM-East-02', 'Succeeded', 'Prod',    NOW() - INTERVAL '3 hours',   NOW() - INTERVAL '2 hours 10 minutes', NULL),
('AA20-VCR',                     'VM-East-03', 'Failed',    'Prod',    NOW() - INTERVAL '4 hours',   NOW() - INTERVAL '3 hours 58 minutes', 'System.Data.SqlClient.SqlException: A network-related or instance-specific error occurred. Pre-login handshake timeout.'),
('RIPA-Booking-Reconciliation',  'VM-West-01', 'Succeeded', 'Prod',    NOW() - INTERVAL '5 hours',   NOW() - INTERVAL '4 hours 30 minutes', NULL),
('HR_Onboarding_DocGen',         'VM-West-03', 'Running',   'Prod',    NOW() - INTERVAL '30 minutes', NULL, NULL),
('Finance_AP_Invoice_Match',     'VM-East-04', 'Queued',    'Prod',    NOW() - INTERVAL '10 minutes', NULL, NULL),

-- Yesterday
('AA20-VCR',                     'VM-East-03', 'Failed',    'Prod',    NOW() - INTERVAL '1 day 2 hours',  NOW() - INTERVAL '1 day 1 hour 58 minutes', 'System.Data.SqlClient.SqlException: Pre-login handshake timeout. TCP Provider error 0.'),
('Cargo_12510_ReCalc',           'VM-East-01', 'Succeeded', 'Prod',    NOW() - INTERVAL '1 day 3 hours',  NOW() - INTERVAL '1 day 2 hours 40 minutes', NULL),
('Loyalty_PointsReconciliation', 'VM-West-01', 'Succeeded', 'Prod',    NOW() - INTERVAL '1 day 4 hours',  NOW() - INTERVAL '1 day 3 hours 20 minutes', NULL),
('TechOps_MEL_Report',          'VM-West-03', 'Failed',    'Prod',    NOW() - INTERVAL '1 day 6 hours',  NOW() - INTERVAL '1 day 5 hours 59 minutes', 'Application timed out waiting for response from SAP. Connection reset by peer.'),
('USPS_OPandClaims_Bulk_Upload', 'VM-East-02', 'Succeeded', 'Prod',    NOW() - INTERVAL '1 day 8 hours',  NOW() - INTERVAL '1 day 7 hours 15 minutes', NULL),

-- 2 days ago
('AA20-VCR',                     'VM-East-03', 'Failed',    'Prod',    NOW() - INTERVAL '2 days 2 hours', NOW() - INTERVAL '2 days 1 hour 58 minutes', 'System.Data.SqlClient.SqlException: Pre-login handshake timeout.'),
('Cargo_12503_NE-Ratings',       'VM-East-01', 'Succeeded', 'Prod',    NOW() - INTERVAL '2 days 3 hours', NOW() - INTERVAL '2 days 2 hours 30 minutes', NULL),
('Finance_GL_JournalEntry',      'VM-East-04', 'Succeeded', 'Prod',    NOW() - INTERVAL '2 days 5 hours', NOW() - INTERVAL '2 days 4 hours 45 minutes', NULL),
('HR_Onboarding_DocGen',         'VM-West-03', 'Succeeded', 'Prod',    NOW() - INTERVAL '2 days 7 hours', NOW() - INTERVAL '2 days 6 hours 30 minutes', NULL),

-- 3 days ago
('RIPA-Booking-Reconciliation',  'VM-West-01', 'Failed',    'Prod',    NOW() - INTERVAL '3 days 1 hour',  NOW() - INTERVAL '3 days 59 minutes', 'Unhandled exception: Element not found on page. Selector: #bookingGrid > tbody > tr:nth-child(1)'),
('Cargo_12510_ReCalc',           'VM-East-01', 'Succeeded', 'Prod',    NOW() - INTERVAL '3 days 4 hours', NOW() - INTERVAL '3 days 3 hours 20 minutes', NULL),
('Loyalty_PointsReconciliation', 'VM-West-01', 'Succeeded', 'Prod',    NOW() - INTERVAL '3 days 6 hours', NOW() - INTERVAL '3 days 5 hours 10 minutes', NULL),

-- NonProd / Dev runs
('AA20-VCR',                     'VM-East-02', 'Succeeded', 'NonProd', NOW() - INTERVAL '6 hours',        NOW() - INTERVAL '5 hours 50 minutes', NULL),
('Cargo_12503_NE-Ratings',       'VM-West-04', 'Failed',    'NonProd', NOW() - INTERVAL '8 hours',        NOW() - INTERVAL '7 hours 58 minutes', 'Test data file not found at expected path: //shared/testdata/cargo_ratings_q2.xlsx'),
('Finance_AP_Invoice_Match',     'VM-West-04', 'Succeeded', 'Dev',     NOW() - INTERVAL '1 day 1 hour',   NOW() - INTERVAL '1 day 30 minutes', NULL),
('HR_Onboarding_DocGen',         'VM-East-02', 'Failed',    'Dev',     NOW() - INTERVAL '1 day 3 hours',  NOW() - INTERVAL '1 day 2 hours 55 minutes', 'ValueError: Template field "employee_id" is required but was empty in source row 14.'),

-- 5-7 days ago
('TechOps_MEL_Report',          'VM-West-03', 'Succeeded', 'Prod',    NOW() - INTERVAL '5 days 2 hours', NOW() - INTERVAL '5 days 1 hour 30 minutes', NULL),
('AA20-VCR',                     'VM-East-03', 'Failed',    'Prod',    NOW() - INTERVAL '5 days 3 hours', NOW() - INTERVAL '5 days 2 hours 58 minutes', 'System.Data.SqlClient.SqlException: Pre-login handshake timeout.'),
('Finance_GL_JournalEntry',      'VM-East-04', 'Succeeded', 'Prod',    NOW() - INTERVAL '5 days 5 hours', NOW() - INTERVAL '5 days 4 hours 40 minutes', NULL),
('Cargo_12503_NE-Ratings',       'VM-East-01', 'Succeeded', 'Prod',    NOW() - INTERVAL '6 days 2 hours', NOW() - INTERVAL '6 days 1 hour 30 minutes', NULL),
('RIPA-Booking-Reconciliation',  'VM-West-01', 'Succeeded', 'Prod',    NOW() - INTERVAL '6 days 4 hours', NOW() - INTERVAL '6 days 3 hours 20 minutes', NULL),
('Loyalty_PointsReconciliation', 'VM-West-01', 'Succeeded', 'Prod',    NOW() - INTERVAL '7 days 1 hour',  NOW() - INTERVAL '7 days 15 minutes', NULL),
('USPS_OPandClaims_Bulk_Upload', 'VM-East-02', 'Succeeded', 'Prod',    NOW() - INTERVAL '7 days 3 hours', NOW() - INTERVAL '7 days 2 hours 10 minutes', NULL),
('HR_Onboarding_DocGen',         'VM-West-03', 'Succeeded', 'Prod',    NOW() - INTERVAL '7 days 6 hours', NOW() - INTERVAL '7 days 5 hours 20 minutes', NULL);

-- Incidents (5 existing incidents)
INSERT INTO incidents (title, severity, status, description, assigned_to, related_bot_run_id, created_at) VALUES
('VM-East-03 recurring SQL timeout — AA20-VCR',         'P2', 'Open',        'AA20-VCR has failed 4 times in the past 7 days on VM-East-03 with SQL pre-login handshake timeout. Likely a network/firewall issue between East region and the SQL endpoint.', 'CoE Team', 3, NOW() - INTERVAL '4 hours'),
('TechOps_MEL_Report SAP connection failure',            'P3', 'In Progress', 'SAP connection reset during MEL report generation. Coordinating with SAP Basis team for connection pool review.', 'Alton Smith-Bey II', 10, NOW() - INTERVAL '1 day 5 hours'),
('VM-West-02 scheduled maintenance — PAD upgrade',       'P4', 'Open',        'VM-West-02 taken offline for PAD upgrade from 2.60 to 2.65. Expected back online by EOD.', 'Srinivasa Dasari', NULL, NOW() - INTERVAL '2 hours'),
('RIPA-Booking UI element not found',                    'P3', 'Resolved',    'Booking reconciliation bot failed due to UI change on the booking portal. Selector updated and tested in NonProd.', 'Revan Potu', 16, NOW() - INTERVAL '3 days'),
('NonProd test data file missing — Cargo ratings',       'P4', 'Closed',      'Test data file was not deployed to the shared drive after environment refresh. File restored from backup.', 'CoE Team', 20, NOW() - INTERVAL '7 hours');

-- Runbooks (6 SOPs)
INSERT INTO runbooks (title, category, content, last_reviewed) VALUES
(
    'Azure SQL Cross-Region Connectivity Troubleshooting',
    'Connectivity',
    'Purpose: Diagnose and resolve SQL connectivity failures between bot runner VMs and Azure SQL endpoints across regions.

Step 1: Verify DNS resolution
  - Open PowerShell on the affected VM
  - Run: nslookup <sql-server-name>.database.windows.net
  - Confirm it resolves to the correct IP in the expected region

Step 2: Test TCP connectivity
  - Run: Test-NetConnection -ComputerName <sql-server-name>.database.windows.net -Port 1433
  - If TcpTestSucceeded = False, proceed to Step 3

Step 3: Check NSG and firewall rules
  - In Azure Portal, navigate to the VM subnet NSG
  - Verify outbound rule allows TCP 1433 to the SQL server IP range
  - Check if any recent route table changes were made

Step 4: Validate service endpoint configuration
  - Confirm Microsoft.Sql service endpoint is enabled on the VM subnet
  - If missing, add it and allow 5 minutes for propagation

Step 5: Test with SSMS
  - Open SSMS on the VM
  - Connect using the same connection string as the bot
  - If SSMS connects but the bot fails, the issue is in the bot connection config

Step 6: Escalation
  - If all above pass but bot still fails, collect a network trace (netsh trace)
  - Open a ticket with Azure Networking support
  - Reference: NSG flow logs in Log Analytics workspace "rpa-coe-logs"',
    CURRENT_DATE - INTERVAL '14 days'
),
(
    'PAD Version Upgrade Procedure',
    'PAD Upgrade',
    'Purpose: Upgrade Power Automate Desktop on bot runner VMs to the target version.

Prerequisites:
  - Confirm target version with CoE team lead
  - Verify the installer is available on the network share: \\shared\installers\PAD\
  - Ensure no bots are scheduled during the maintenance window

Step 1: Stop running flows
  - Open Power Automate Desktop on the VM
  - Cancel any queued or running flows
  - Wait for graceful completion (max 10 min)

Step 2: Uninstall current version
  - Open Programs and Features
  - Uninstall "Power Automate" (not "Power Automate Desktop" — naming changed in 2.60+)
  - Reboot the VM

Step 3: Install new version
  - Run the installer from the network share as Administrator
  - Use silent install: Setup.Microsoft.PowerAutomate.exe -Silent -Install -ACCEPTEULA
  - Wait for completion (~3 minutes)

Step 4: Verify installation
  - Open PowerShell: Get-WmiObject -Class Win32_Product | Where-Object {$_.Name -like "*Power Automate*"}
  - Confirm version matches target

Step 5: Register machine
  - Open Power Automate Desktop
  - Sign in with the service account
  - Verify machine registration in Power Automate portal

Step 6: Run smoke test
  - Trigger a low-risk bot (e.g., Cargo_12503_NE-Ratings) manually
  - Confirm successful completion
  - Update the VM status record in the tracking sheet',
    CURRENT_DATE - INTERVAL '7 days'
),
(
    'Bot Failure Triage — General Procedure',
    'Bot Failure',
    'Purpose: Standard triage process for any bot failure in Production.

Step 1: Identify the failure
  - Check the bot run log for error message and stack trace
  - Classify the error type:
    a) Infrastructure (network, VM, SQL) → check VM health and connectivity
    b) Application (UI change, data issue) → check the target application
    c) Data (missing file, bad input) → check data source and format

Step 2: Check for patterns
  - Query recent runs: Has this bot failed before with the same error?
  - If recurring (3+ times in 7 days), escalate to P2
  - If first occurrence, classify as P3

Step 3: Quick fixes to attempt
  - Infrastructure: Restart the VM, re-register the machine
  - Application: Check if the target app had a recent deployment
  - Data: Verify source file exists and format matches expected schema

Step 4: Notify stakeholders
  - For P1/P2: Notify the bot owner and CoE team lead immediately via Teams
  - For P3/P4: Add to the daily triage queue

Step 5: Document resolution
  - Update the incident ticket with root cause and fix applied
  - If a code change was needed, create a PR and follow the standard ALM process',
    CURRENT_DATE - INTERVAL '10 days'
),
(
    'VM Health Check and Recovery',
    'VM Issue',
    'Purpose: Diagnose and recover unresponsive or degraded bot runner VMs.

Step 1: Check VM status in Azure Portal
  - Navigate to the VM resource
  - Check "Overview" tab: Running / Stopped / Deallocated
  - If Stopped, start the VM and wait 3 minutes

Step 2: Check resource utilization
  - In Azure Monitor, check CPU and Memory metrics for the last hour
  - CPU > 90% sustained for 15+ min → possible runaway process
  - Memory > 95% → possible memory leak in a bot

Step 3: Remote into the VM
  - RDP into the VM using the service account
  - Open Task Manager and check for:
    a) Hung PAD processes (PAD.Console.Host.exe)
    b) Excessive browser instances (chrome.exe / msedge.exe)
    c) High memory consumers

Step 4: Kill stuck processes
  - If PAD processes are hung: taskkill /F /IM PAD.Console.Host.exe
  - If browser instances are excessive: taskkill /F /IM msedge.exe
  - Restart the Power Automate service

Step 5: Validate recovery
  - Run: Test-NetConnection -ComputerName <sql-server> -Port 1433
  - Open PAD and verify machine is registered
  - Trigger a smoke test bot

Step 6: If VM is unrecoverable
  - Deallocate the VM in Azure Portal
  - Wait 2 minutes, then start it
  - If still failing, open a ticket with Azure VM support',
    CURRENT_DATE - INTERVAL '5 days'
),
(
    'Network Share Connectivity for Bot Data Files',
    'Connectivity',
    'Purpose: Troubleshoot bots that fail because they cannot access files on network shares.

Step 1: Verify the share path
  - Confirm the UNC path is correct: \\server\share\folder
  - Test from the VM: dir \\server\share\folder

Step 2: Check credentials
  - Bots run under a service account — verify it has read access to the share
  - Run: net use \\server\share /user:DOMAIN\serviceaccount

Step 3: Check DNS
  - Run: nslookup server.domain.com
  - If DNS fails, use the IP address as a workaround and escalate to network team

Step 4: Check firewall
  - SMB uses port 445 — verify outbound access:
  - Test-NetConnection -ComputerName server -Port 445

Step 5: Common fixes
  - Stale credential cache: net use * /delete /yes, then re-map
  - DNS propagation: ipconfig /flushdns
  - Group Policy refresh: gpupdate /force',
    CURRENT_DATE - INTERVAL '21 days'
),
(
    'Handling PAD Machine Registration Failures',
    'PAD Upgrade',
    'Purpose: Resolve issues where a bot runner VM cannot register with Power Automate after a PAD upgrade.

Step 1: Verify PAD version
  - Open PAD → Help → About
  - Confirm version matches the approved version (currently 2.65.145.26040)

Step 2: Check service account sign-in
  - Sign out of PAD and sign back in with the service account
  - If MFA is prompted, use the shared MFA device or contact the identity team

Step 3: Check machine group membership
  - In Power Automate portal → Machines → Machine groups
  - Verify the VM is listed in the correct machine group
  - If missing, re-add it

Step 4: Re-register the machine
  - In PAD Settings → Machine settings → Remove this machine
  - Close PAD
  - Reopen PAD and follow the machine registration wizard

Step 5: Verify in portal
  - Go to Power Automate portal → Machines
  - Confirm the machine shows "Connected" status
  - Trigger a test flow targeting this machine',
    CURRENT_DATE - INTERVAL '7 days'
);

COMMIT;
