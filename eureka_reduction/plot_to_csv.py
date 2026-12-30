import h5py
import numpy as np

# === EDIT THIS PATH ===
h5_path = '/mnt/data1/samir/Eureka/gj3929b/eclipse4/S4/S4_2026-06-24_gj3929b_run1/ap5_bg8_13/S4_gj3929b_ap5_bg8_13_LCData.h5'
output_csv = '/mnt/data1/samir/Eureka/gj3929b/eclipse4/S4/S4_2026-06-24_gj3929b_run1/ap5_bg8_13/LC_15microns_E4.csv'

# === Auto-detect flux/time column names (works for both Stage3 SpecData
#     and Stage4 LCData style h5 files) ===
f = h5py.File(h5_path, 'r')

time = np.array(f['time'])

if 'aplev' in f:          # Stage 3 photometry (SpecData.h5)
    flux = np.array(f['aplev'])
    err  = np.array(f['aperr'])
elif 'data' in f:         # Stage 4 (LCData.h5)
    flux = np.array(f['data'])
    err  = np.array(f['err'])
else:
    raise KeyError(f"Couldn't find flux column. Available keys: {list(f.keys())}")

f.close()

# Flatten in case of multi-channel (nspecchan > 1) shape (n_channels, n_time)
if flux.ndim > 1:
    flux = flux[0, :] if flux.shape[0] < flux.shape[1] else flux[:, 0]
    err  = err[0, :]  if err.shape[0]  < err.shape[1]  else err[:, 0]
else:
    flux = flux.flatten()
    err  = err.flatten()

np.savetxt(output_csv,
           np.column_stack([time, flux, err]),
           header='time,flux,err',
           delimiter=',')

print(f"Saved {len(time)} points to {output_csv}")