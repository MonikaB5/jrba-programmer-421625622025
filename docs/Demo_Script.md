# Demo Video Script (maximum 3 minutes)

Register number: 421625622025  
Suggested file name: `SP_421625622025_Demo.mp4`

## 1. Open the project

Show the VS Code folder and run:

```powershell
cd C:\Users\MONIKA\OneDrive\Desktop\Assessment\jrba-programmer
```

## 2. Summary command

```powershell
python vps.py summary data/bookings.csv
```

Expected output:

```text
Valid bookings: 11
Rejected rows: 7
Total charge: Rs 2085
By service: express=4, fragile=3, standard=4
```

## 3. Export command and JSON

```powershell
python vps.py export data/bookings.csv out/report.json
```

Open `out/report.json` and show `valid_parcels`, `rejected_rows` and the summary block.

## 4. Successful route

```powershell
python vps.py route Tiruchirappalli Madurai
```

Expected output:

```text
Tiruchirappalli -> Dindigul -> Madurai (165 km)
```

## 5. Route with no connection

```powershell
python vps.py route Tiruchirappalli Rameswaram
```

Expected output:

```text
No route found from Tiruchirappalli to Rameswaram
```

## 6. Missing-file error

```powershell
python vps.py summary data/not_found.csv
```

Expected output on stderr:

```text
Error: file not found: data/not_found.csv
```

## 7. Passing pytest results

```powershell
python -m pytest -q
```

Expected final line:

```text
46 passed in 0.xx s
```

End by showing the green Actions run link: https://github.com/MonikaB5/jrba-programmer-421625622025/actions/runs/49567593071
