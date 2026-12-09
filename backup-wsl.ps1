#Requires -Version7
<#
.SYNOPSIS
    Export the WSL distribution to a VHDX file.
.DESCRIPTION
    Make sure to replace "Ubuntu" with the name of your WSL distribution if it's
    different. Also, change the path in the FILENAME variable to your desired
    backup location.
.EXAMPLE
    backup-wsl.ps1 "E:\Ubuntu-2026-12-01.vhdx"
#>

param(
    [parameter(mandatory=$true)][string]$backup_dest
)

wsl --shutdown
Start-Sleep -Seconds 8
wsl --export --format vhd Ubuntu "$backup_dest"
