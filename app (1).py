# ============================================================================
# APRIL Bilateral Facilities Dashboard - Streamlit App
# ============================================================================
# Requirements:
#   pip install streamlit pandas
#
# To run:
#   streamlit run app.py
# ============================================================================

import streamlit as st
import pandas as pd
import re

# ---------------------------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="APRIL Bilateral Facilities Dashboard",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Embedded Data (self-contained – no external file needed)
# ---------------------------------------------------------------------------
DATA = [
    {'Bank Name': 'Bank of China (Hong Kong) Limited', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': '11/09/2018 amended on 20/03/2024', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 11/09/18'},
    {'Bank Name': 'Bank of China (Hong Kong) Limited', 'Location': 'HK', 'Borrower': 'AFPT', 'Date of facility': '2024-11-26 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'Bank of China (Hong Kong) Limited', 'Location': 'HK', 'Borrower': 'AIE, AFPT, IWC, ASHK, ASCH', 'Date of facility': '2025-05-28 00:00:00', 'Currency': 'USD', 'Quantum': '85000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'Bank of China, Macau branch', 'Location': 'HK', 'Borrower': 'ICL', 'Date of facility': '2024-03-01 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'Bank of China, Macau branch', 'Location': 'HK', 'Borrower': 'ASCH', 'Date of facility': '2025-04-01 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'Bank of Communications, HK', 'Location': 'HK', 'Borrower': 'IWC', 'Date of facility': '3/10/16, amended on 8/12/17, 1/3/19, 10/1/20, 22/3/23', 'Currency': 'USD', 'Quantum': '70000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 13/10/16'},
    {'Bank Name': 'Bank of East Asia, HK', 'Location': 'HK', 'Borrower': 'ASCH, ASHK', 'Date of facility': '2024-11-25 00:00:00', 'Currency': 'USD', 'Quantum': '18,000,000, 2,000,000', 'Type of facility': 'Trade Finance and Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 20/05/2024'},
    {'Bank Name': 'Bank Sinopac, HK', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': 'Negotiating', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Negotiating', 'Security Package': 'Negotiating'},
    {'Bank Name': 'Cathay United Bank', 'Location': 'HK', 'Borrower': 'ASHK, AIE', 'Date of facility': '2025-09-09 00:00:00', 'Currency': 'USD', 'Quantum': '15000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 09/09/25'},
    {'Bank Name': 'Cathay United Bank', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': '2025-10-03 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 3/10/25'},
    {'Bank Name': 'Changhwa Commercial Bank', 'Location': 'HK', 'Borrower': 'AFPT', 'Date of facility': '27/8/2024 amended on 29/07/25', 'Currency': 'USD', 'Quantum': '30000000', 'Type of facility': 'Trade Finance', 'Tenure': '2025-06-30 00:00:00', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 03/09/24'},
    {'Bank Name': 'China CITIC Bank International Limited', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': '16/7/2020, amended on 26/06/23', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 16/07/20'},
    {'Bank Name': 'China CITIC Bank International Limited', 'Location': 'HK', 'Borrower': 'ASCH', 'Date of facility': '2017-12-07 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 21/07/21'},
    {'Bank Name': 'China CITIC Bank International Limited', 'Location': 'HK', 'Borrower': 'ASHK , IWC, ASCH, AIE, GGTMCO AFEM, AFPT', 'Date of facility': '12/6/2021, ISDA dd 16/07/2020 amended on 26/06/2023', 'Currency': 'USD', 'Quantum': '80000000', 'Type of facility': 'Trade Finance and Derivatives', 'Tenure': 'Undefined', 'Status': 'Negotiating', 'Security Package': 'APRIL Guarantee dd 26/04/21, APRIHL Guarantee dd 16/07/20'},
    {'Bank Name': 'China Minsheng Banking Corp', 'Location': 'HK', 'Borrower': 'ASCH', 'Date of facility': '2022-11-29 00:00:00', 'Currency': 'USD', 'Quantum': '57000000', 'Type of facility': 'Trade Finance and Derivatives', 'Tenure': '5 years', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'Dah Sing Bank', 'Location': 'HK', 'Borrower': 'ASHK, ASCH', 'Date of facility': '21/11/2018, amended on 29/07/19, 20/03/24', 'Currency': 'USD', 'Quantum': '20000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 14/12/18'},
    {'Bank Name': 'E-Sun Bank', 'Location': 'HK', 'Borrower': 'ASHK', 'Date of facility': '2024-04-02 00:00:00', 'Currency': 'USD', 'Quantum': '25000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 24/10/18'},
    {'Bank Name': 'E-Sun Bank', 'Location': 'HK', 'Borrower': 'AFPT', 'Date of facility': '24/3/2024 amended on 27/06/25', 'Currency': 'USD', 'Quantum': '25000000', 'Type of facility': 'Trade Finance and Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 24/07/24, DFF Guarantee dd 24/07/24'},
    {'Bank Name': 'Fubon Bank', 'Location': 'HK', 'Borrower': 'AIE, AFPT, IWC', 'Date of facility': '26/07/22 amended on 28/2/2025', 'Currency': 'USD', 'Quantum': '50,000,000, 20,000,000', 'Type of facility': 'Trade Finance and Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 28/03/25, APRIHL Guarantee dd 28/03/25'},
    {'Bank Name': 'Goldman Sachs International', 'Location': 'HK', 'Borrower': 'ASCH', 'Date of facility': '2018-05-03 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'N/A', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 19/02/18'},
    {'Bank Name': 'Habib Bank Zurich (Hong Kong) Limited', 'Location': 'HK', 'Borrower': 'AFT', 'Date of facility': '28/6/2022 amended on 07/05/25', 'Currency': 'USD', 'Quantum': '7640000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'PVHL Guarantee dd 28/02/22'},
    {'Bank Name': 'ICBC (Asia) Limited, Hong Kong', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': '2019-03-05 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 05/03/19'},
    {'Bank Name': 'ICBC (Asia) Limited, Hong Kong', 'Location': 'HK', 'Borrower': 'ASCH', 'Date of facility': '2022-04-04 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': '2024-11-24 00:00:00', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 04/04/22'},
    {'Bank Name': 'ICBC (Asia) Limited, Hong Kong', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': '2021-05-11 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'ICBC (Asia) Limited, Hong Kong', 'Location': 'HK', 'Borrower': 'AIE, ASHK, GGTMCO', 'Date of facility': 'Negotiating', 'Currency': 'USD', 'Quantum': '50000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Negotiating', 'Security Package': 'APRIL Guarantee dd 23/11/21'},
    {'Bank Name': 'ICBC, Jiangmen Xinhui', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': '2023-02-09 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'ICBC, Jiangmen Xinhui', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': '2024-03-06 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': '5 years', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'ICBC, Jiangmen Xinhui', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': '2025-05-29 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'ICBC, Jiangmen Xinhui', 'Location': 'HK', 'Borrower': 'ASHK', 'Date of facility': '2022-08-18 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'ICBC, Jiangmen Xinhui', 'Location': 'HK', 'Borrower': 'ASHK', 'Date of facility': '2025-05-09 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'ICBC, Jiangmen Xinhui', 'Location': 'HK', 'Borrower': 'AFEM', 'Date of facility': '2022-08-18 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'ICBC, Jiangmen Xinhui', 'Location': 'HK', 'Borrower': 'AFEM', 'Date of facility': '2025-05-29 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'ICBC, Jiangmen Xinhui', 'Location': 'HK', 'Borrower': 'AFPT', 'Date of facility': 'Negotiating', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Negotiating', 'Security Package': 'Nil'},
    {'Bank Name': 'ICBC, Jiangmen Xinhui', 'Location': 'HK', 'Borrower': 'AFPT', 'Date of facility': 'Negotiating', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': '10 years', 'Status': 'Negotiating', 'Security Package': 'Nil'},
    {'Bank Name': 'ICICI Bank Limited', 'Location': 'HK', 'Borrower': 'ASCH', 'Date of facility': '2017-12-06 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 06/12/17'},
    {'Bank Name': 'Industrial Bank Co., Ltd', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': '2025-07-01 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'Intesa Sanpaolo, Hong Kong', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': '11/12/2018 amended on 21/01/22', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'SGF Guarantee dd 01/10/24, APRIHL Guarantee dd 01/10/24'},
    {'Bank Name': 'Intesa Sanpaolo, Hong Kong', 'Location': 'HK', 'Borrower': 'ASCH, ASHK, IWC, AFPT, AIE', 'Date of facility': '10/12/2021, amended on 2/3/2022, further amended on 5/7/2022, renewed 10/10/2024', 'Currency': 'USD', 'Quantum': '50000000', 'Type of facility': 'Trade Finance and Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 09/07/22'},
    {'Bank Name': 'Intesa Sanpaolo, Hong Kong', 'Location': 'HK', 'Borrower': 'ASCH', 'Date of facility': '11/08/2015, amended on 26/06/2020', 'Currency': 'EUR', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 25/08/25'},
    {'Bank Name': 'Intesa Sanpaolo, Hong Kong', 'Location': 'HK', 'Borrower': 'AFPT', 'Date of facility': '2020-08-21 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Clean'},
    {'Bank Name': 'Maybank, Hong Kong', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': '23/7/2020, novated on 26/06/2023, further amended on 05/03/2024', 'Currency': 'USD', 'Quantum': '5000000', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 14/11/19'},
    {'Bank Name': 'Maybank, Hong Kong', 'Location': 'HK', 'Borrower': 'AIE, APRIL', 'Date of facility': '28/10/2019, amended on 26/05/2020, 27/06/2023', 'Currency': 'USD', 'Quantum': '30000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 14/11/19'},
    {'Bank Name': 'Maybank, Hong Kong', 'Location': 'HK', 'Borrower': 'ASHK', 'Date of facility': '28/10/2019, amended on 26/05/2020, 21/06/2023, 02/01/2024, 22/02/2024 and 22/09/2025', 'Currency': 'USD', 'Quantum': '20000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd 14/11/19'},
    {'Bank Name': 'MUFG, Singapore', 'Location': 'HK', 'Borrower': 'ASCH', 'Date of facility': 'Negotiating', 'Currency': 'USD', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Negotiating', 'Security Package': 'APRIL Guarantee'},
    {'Bank Name': 'Nanyang Commercial Bank', 'Location': 'HK', 'Borrower': 'ASCH', 'Date of facility': '2023-05-03 00:00:00', 'Currency': 'USD', 'Quantum': '11150000', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'Shanghai PuDong Development Bank, SG', 'Location': 'HK', 'Borrower': 'ASCH', 'Date of facility': '2023-01-13 00:00:00', 'Currency': 'USD', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIL Guarantee dd  04/01/23'},
    {'Bank Name': 'Taishin International Bank, Hong Kong', 'Location': 'HK', 'Borrower': 'AIE', 'Date of facility': '31/1/2024 (ISDA dd 20/12/2018, amended on 01/03/24, 07/04/25)', 'Currency': 'USD', 'Quantum': '80000000', 'Type of facility': 'Trade Finance and Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL + SGF Guarantee dd 23/01/25'},
    {'Bank Name': 'Arab Banking Corporation', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '2024-12-20 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 20/12/24'},
    {'Bank Name': 'Arab Banking Corporation', 'Location': 'SG', 'Borrower': 'AIE, AFPT', 'Date of facility': 'Negotiating', 'Currency': 'USD', 'Quantum': '10000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Negotiating', 'Status': 'Negotiating', 'Security Package': 'APRIL Guarantee'},
    {'Bank Name': 'BBVA, SG', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '2026-04-22 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 22/05/26'},
    {'Bank Name': 'Bank of East Asia', 'Location': 'SG', 'Borrower': 'ASCH', 'Date of facility': '2023-01-17 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'Barclays Bank plc', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '14/03/2019, amended on 14/10/24', 'Currency': 'USD', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 20/12/19'},
    {'Bank Name': 'BNP Paribas', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '2026-03-30 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 30/03/26'},
    {'Bank Name': 'China Construction Bank', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '2025-02-04 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'Nil'},
    {'Bank Name': 'Deutsche Bank', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '2024-06-11 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 11/06/2024'},
    {'Bank Name': 'DZ Bank AG, Singapore Branch', 'Location': 'SG', 'Borrower': 'APRIL, AFPT, APPT, AFEM', 'Date of facility': '2025-04-21 00:00:00', 'Currency': 'USD', 'Quantum': '40000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 28/05/25, SGF Guarantee dd 28/05/25'},
    {'Bank Name': 'Emirates NBD', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '10/4/2023 amended on 15/05/25', 'Currency': 'USD', 'Quantum': '30000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 14/04/23'},
    {'Bank Name': 'Emirates NBD', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '18/10/2016, amended on 15/05/25', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 14/04/23'},
    {'Bank Name': 'First Abu Dhabi Bank', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '2025-03-26 00:00:00', 'Currency': 'USD', 'Quantum': '10000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 21/04/25'},
    {'Bank Name': 'Mizuho', 'Location': 'SG', 'Borrower': 'AIE, AFBT, AFT', 'Date of facility': 'Negotiating', 'Currency': 'Negotiating', 'Quantum': 'Negotiating', 'Type of facility': 'Negotiating', 'Tenure': 'Negotiating', 'Status': 'Negotiating', 'Security Package': 'Negotiating'},
    {'Bank Name': 'MUFG, Singapore', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '25/04/2022, amended on 15/03/2024', 'Currency': 'USD', 'Quantum': '25000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 05/12/24  , DFF Guarantee dd 05/12/24, SGF Guarantee dd 05/12/24'},
    {'Bank Name': 'MUFG, Singapore', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '18/8/2021, amended on 05/12/24', 'Currency': 'EUR', 'Quantum': '16600000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 05/12/24, DFF Guarantee dd 05/12/24, SGF Guarantee dd 05/12/24'},
    {'Bank Name': 'MUFG, Singapore', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '2/1/2019, amended on 30/12/2019, further amended on 30/12/2020, 05/12/24', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 05/12/24 , DFF Guarantee dd 05/12/24, SGF Guarantee dd 05/12/24'},
    {'Bank Name': 'MUFG, Singapore', 'Location': 'SG', 'Borrower': 'AIE, AFPT, AFT', 'Date of facility': '07/11/24 amended on 23/05/25', 'Currency': 'USD', 'Quantum': '50000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL  Guarantee dd 05/12/24,  DFF  Guarantee dd 05/12/24, SGF Guarantee dd 05/12/24'},
    {'Bank Name': 'MUFG, India', 'Location': 'SG', 'Borrower': 'OCPL', 'Date of facility': '2024-10-24 00:00:00', 'Currency': 'INR', 'Quantum': '1450000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Negotiating', 'Status': 'Negotiating', 'Security Package': 'Negotiating'},
    {'Bank Name': 'MUFG, Jakarta', 'Location': 'SG', 'Borrower': 'RAPP', 'Date of facility': '2024-01-31 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 24/07/2019'},
    {'Bank Name': 'MUFG, Malaysia', 'Location': 'SG', 'Borrower': 'AFEM, AFPT', 'Date of facility': '17/04/2017, amended on 19/06/2017, amended on 21/09/2018, amended on 16/06/2020, amended on 8/12/2021, further amended 11/03/2024', 'Currency': 'USD', 'Quantum': '75000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL dd 24/09/24 , DFF dd 24/09/24, SGF dd 24/09/24, MFF dd 24/09/24 , SGF Guarantee dd 24/09/24'},
    {'Bank Name': 'Nomura Singapore Limited', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '09/07/2018, amended on 19/05/2020, further amended 19/11/24', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 31/01/25'},
    {'Bank Name': 'Shanghai Pudong Bank, Singapore', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '12/2/2020, amended on 21/08/24', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 12/02/2020, amended on 21/08/24'},
    {'Bank Name': 'Taishin International Bank, Singapore', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '2024-12-06 00:00:00', 'Currency': 'N/A', 'Quantum': '25000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 30/12/24, SGF Guarantee dd 30/12/24'},
    {'Bank Name': 'UBS, Singapore', 'Location': 'SG', 'Borrower': 'AIE', 'Date of facility': '2024-08-21 00:00:00', 'Currency': 'N/A', 'Quantum': 'N/A', 'Type of facility': 'Derivatives', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'APRIHL Guarantee dd 21/08/2024'},
    {'Bank Name': 'First Abu Dhabi Bank', 'Location': 'UAE', 'Borrower': 'AFPT', 'Date of facility': '2025-09-02 00:00:00', 'Currency': 'USD', 'Quantum': '30000000', 'Type of facility': 'Trade Finance', 'Tenure': 'Undefined', 'Status': 'Current', 'Security Package': 'AFPT Security over Movable Assets dd 02/09/25'},
]

@st.cache_data
def load_data():
    """Return the facilities data as a DataFrame."""
    return pd.DataFrame(DATA)

df = load_data()

# ---------------------------------------------------------------------------
# Helper: extract guarantor names from the Security Package column
# ---------------------------------------------------------------------------
@st.cache_data
def extract_guarantors(series):
    """Parse 'Security Package' values and return a sorted list of unique
    guarantor names found with the pattern '<NAME> Guarantee'."""
    guarantors = set()
    for val in series:
        matches = re.findall(r"([A-Z]{2,})\s+Guarantee", str(val))
        for m in matches:
            guarantors.add(m)
    return sorted(guarantors)

guarantor_list = extract_guarantors(df["Security Package"])

# ---------------------------------------------------------------------------
# Sidebar Filters
# ---------------------------------------------------------------------------
st.sidebar.header("🔍 Filters")

# Location filter
locations = ["All"] + sorted(df["Location"].unique().tolist())
sel_location = st.sidebar.selectbox("Location", locations)

# Bank Name filter
bank_names = ["All"] + sorted(df["Bank Name"].unique().tolist())
sel_bank = st.sidebar.selectbox("Bank Name", bank_names)

# Borrower filter
all_borrowers = set()
for b in df["Borrower"]:
    for part in str(b).split(","):
        part = part.strip()
        if part and part != "N/A":
            all_borrowers.add(part)
borrower_options = ["All"] + sorted(all_borrowers)
sel_borrower = st.sidebar.selectbox("Borrower", borrower_options)

# Facility Type filter
fac_types = ["All"] + sorted(df["Type of facility"].unique().tolist())
sel_facility = st.sidebar.selectbox("Type of Facility", fac_types)

# Status filter
statuses = ["All"] + sorted(df["Status"].unique().tolist())
sel_status = st.sidebar.selectbox("Status", statuses)

# ---------------------------------------------------------------------------
# Apply Filters
# ---------------------------------------------------------------------------
filtered = df.copy()

if sel_location != "All":
    filtered = filtered[filtered["Location"] == sel_location]

if sel_bank != "All":
    filtered = filtered[filtered["Bank Name"] == sel_bank]

if sel_borrower != "All":
    filtered = filtered[filtered["Borrower"].str.contains(sel_borrower, case=False, na=False)]

if sel_facility != "All":
    filtered = filtered[filtered["Type of facility"] == sel_facility]

if sel_status != "All":
    filtered = filtered[filtered["Status"] == sel_status]

# ---------------------------------------------------------------------------
# Title
# ---------------------------------------------------------------------------
st.title("🏦 APRIL Bilateral Facilities Dashboard")
st.caption("Data as at 02 June 2026 · Use the sidebar filters to narrow down the results.")

# ---------------------------------------------------------------------------
# Summary Metrics
# ---------------------------------------------------------------------------
def parse_quantum(val):
    """Try to convert a Quantum string to a numeric value."""
    if val in ("N/A", "Nil", "Negotiating", ""):
        return 0
    # Remove commas and take the first number if multiple
    parts = str(val).split(",")
    # Try to rejoin if it was a single number with thousand separators
    joined = val.replace(",", "")
    try:
        return float(joined)
    except ValueError:
        # Multiple distinct amounts separated by comma – sum them
        total = 0
        buffer = ""
        for p in parts:
            buffer += p
            try:
                total += float(buffer.replace(",", "").strip())
                buffer = ""
            except ValueError:
                buffer += ","
        return total

total_facilities = len(filtered)
current_count = len(filtered[filtered["Status"] == "Current"])
negotiating_count = len(filtered[filtered["Status"] == "Negotiating"])
terminated_count = len(filtered[filtered["Status"].str.contains("Terminat", case=False, na=False)])

total_quantum = filtered["Quantum"].apply(parse_quantum).sum()

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Facilities", total_facilities)
col2.metric("Current", current_count)
col3.metric("Negotiating", negotiating_count)
col4.metric("Terminated / Cancelled", terminated_count)
col5.metric("Total Quantum (USD)", f"${total_quantum:,.0f}" if total_quantum else "N/A")

st.divider()

# ---------------------------------------------------------------------------
# Main Data Table
# ---------------------------------------------------------------------------
st.subheader("📋 Facilities List")
st.dataframe(
    filtered,
    use_container_width=True,
    hide_index=True,
    height=min(len(filtered) * 38 + 40, 600),
)

st.divider()

# ---------------------------------------------------------------------------
# Guarantor Analysis
# ---------------------------------------------------------------------------
st.subheader("🔐 Guarantor Analysis")

if guarantor_list:
    sel_guarantor = st.selectbox(
        "Select a Guarantor",
        ["All"] + guarantor_list,
        help="Filter facilities by the guarantor mentioned in the Security Package.",
    )

    if sel_guarantor == "All":
        # Show summary counts for each guarantor
        rows = []
        for g in guarantor_list:
            pattern = rf"{re.escape(g)}\s+Guarantee"
            count = filtered["Security Package"].str.contains(pattern, flags=re.IGNORECASE, na=False).sum()
            rows.append({"Guarantor": g, "Number of Guarantees": count})
        summary_df = pd.DataFrame(rows).sort_values("Number of Guarantees", ascending=False).reset_index(drop=True)
        st.dataframe(summary_df, use_container_width=True, hide_index=True)
    else:
        pattern = rf"{re.escape(sel_guarantor)}\s+Guarantee"
        guarantor_filtered = filtered[filtered["Security Package"].str.contains(pattern, flags=re.IGNORECASE, na=False)]
        st.metric(f"Facilities with {sel_guarantor} Guarantee", len(guarantor_filtered))
        st.dataframe(guarantor_filtered, use_container_width=True, hide_index=True)
else:
    st.info("No guarantor information found in the filtered data.")

# ---------------------------------------------------------------------------
# Status Breakdown
# ---------------------------------------------------------------------------
st.divider()
st.subheader("📊 Status Breakdown")
status_counts = filtered["Status"].value_counts().reset_index()
status_counts.columns = ["Status", "Count"]
st.bar_chart(status_counts.set_index("Status"))

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.divider()
st.caption("Built with Streamlit · Data source: APRIL Bilateral Facilities dd 02.06.26.xlsx")
