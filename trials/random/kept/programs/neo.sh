#!/bin/bash
# neo.sh ra dec rad_deg out.csv : NEOWISE single exposures (IRSA TAP)
curl -sSL -m 580 -o $4 -w "%{http_code} %{size_download} %{time_total}\n" -G https://irsa.ipac.caltech.edu/TAP/sync --data-urlencode "FORMAT=csv" --data-urlencode "QUERY=SELECT ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w1snr,w2snr,w1rchi2,w2rchi2,cc_flags,qual_frame,qi_fact,saa_sep,moon_masked,nb,allwise_cntr,sso_flg FROM neowiser_p1bs_psd WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',$1,$2,$3))=1"
