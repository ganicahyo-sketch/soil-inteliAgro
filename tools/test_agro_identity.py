#!/usr/bin/env python3
"""Static checks that Agro identity is independent from Soil-IntelliSense Estate."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
checks = []
def check(label, ok):
    checks.append((label, bool(ok)))
gradle = (ROOT / "app/build.gradle.kts").read_text()
manifest = (ROOT / "app/src/main/AndroidManifest.xml").read_text()
db = (ROOT / "app/src/main/java/id/ac/uns/soilintellisense/SoilIntelliSenseLocalDb.kt").read_text()
backup = (ROOT / "app/src/main/java/id/ac/uns/soilintellisense/LocalDatabaseBackup.kt").read_text()
main = (ROOT / "app/src/main/java/id/ac/uns/soilintellisense/MainActivity.kt").read_text()
reminder = (ROOT / "app/src/main/java/id/ac/uns/soilintellisense/SoilReminder.kt").read_text()
check("Agro has unique applicationId", 'applicationId = "id.ac.uns.soilintellisense.agro"' in gradle)
check("Estate applicationId is not used by Agro build", 'applicationId = "id.ac.uns.soilintellisense"' not in gradle)
check("app label is Soil-IntelliSense Agro", 'android:label="Soil-IntelliSense Agro"' in manifest)
check("Agro version is 1.0.2", 'versionName = "1.0.2"' in gradle and 'versionCode = 3' in gradle)
check("Agro has a separate database filename", 'soil_intellisense_agro.db' in db and 'soil_intellisense_native.db' not in db)
check("backup uses Agro-specific format marker", 'soil-intellisense-agro-backup' in backup and 'soil-intellisense-backup"' not in backup)
check("backup identifies Agro app and schema v7", 'Soil-IntelliSense Agro' in backup and 'databaseSchemaVersion", 7' in backup and 'in 5..7' in backup)
check("main UI uses Agro display name and version", 'Soil-IntelliSense Agro' in main and 'v1.0.2' in main)
check("USB permission action is scoped to Agro", 'id.ac.uns.soilintellisense.agro.USB_PERMISSION.NATIVE' in main)
check("reminder action is scoped to Agro", 'id.ac.uns.soilintellisense.agro.SHOW_REMINDER' in reminder)
check("FileProvider authority follows unique applicationId", 'authorities="${applicationId}.fileprovider"' in manifest)
for label, ok in checks:
    print(("PASS" if ok else "FAIL") + "  " + label)
print(f"{sum(ok for _, ok in checks)}/{len(checks)} identity checks passed")
raise SystemExit(0 if all(ok for _, ok in checks) else 1)
