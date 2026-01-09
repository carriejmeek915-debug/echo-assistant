# PowerShell script to create a scheduled task for the Echo application

$taskName = "EchoApp"
$taskDescription = "Runs the Echo application on startup."
$taskPath = "C:\path\to\your\python.exe"  # Update this to the path of your Python executable
$scriptPath = "C:\path\to\your\echo-app\src\main.py"  # Update this to the path of your main.py file

# Create the action to run the Python script
$action = New-ScheduledTaskAction -Execute $taskPath -Argument $scriptPath

# Create the trigger to run at logon
$trigger = New-ScheduledTaskTrigger -AtLogOn

# Create the principal for the task
$principal = New-ScheduledTaskPrincipal -UserId "SYSTEM" -LogonType ServiceAccount

# Register the scheduled task
Register-ScheduledTask -Action $action -Trigger $trigger -Principal $principal -Description $taskDescription -TaskName $taskName -User "NT AUTHORITY\SYSTEM" -Password $null