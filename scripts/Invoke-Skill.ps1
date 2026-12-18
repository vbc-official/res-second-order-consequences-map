<#
.SYNOPSIS
PowerShell runner for standalone skill repository res-second-order-consequences-map.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/res-second-order-consequences-map'
)

$ErrorActionPreference = 'Stop'
$SkillId = '453'
$SkillSlug = 'res-second-order-consequences-map'
$RepoUrl = 'https://github.com/vbc-official/res-second-order-consequences-map.git'

$RequiredInputs = @(
    @{ Field = 'Proposed Decision'; Detail = 'Specific action, policy change, product launch, or resource reallocation under consideration.' },
    @{ Field = 'Primary Objective'; Detail = 'The intended first-order benefit or metric the decision aims to improve.' },
    @{ Field = 'Key Stakeholders'; Detail = 'All affected groups: customers, competitors, employees, partners, and regulators.' },
    @{ Field = 'Time Horizon'; Detail = 'Evaluation window (e.g., 3 months, 12 months, 36 months) relevant to the decision''s lifecycle.' }
)
$Checklist = @(
    'Structured 1st-, 2nd-, and 3rd-order consequence tree or matrix.',
    'Stakeholder incentive and gaming risk assessment.',
    'Impact, likelihood, and reversibility scoring table.',
    'Mitigation guardrails and leading indicator dashboard spec.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Mapping Second- and Third-Order Consequences of Major Decisions'
            Category = 'Research, Learning & Critical Thinking'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
