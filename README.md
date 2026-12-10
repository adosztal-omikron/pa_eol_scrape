# Palo Alto EOL scrape

Web scraping from a static HTML page. Output:

```python
{' PAN-PA-7000-DPC-A,': {'date': 'Dec 31, 2030',
                         'last_os': 'PAN-OS 11.2\n'
                                    '\n'
                                    'Standard Support: Until May 2, 2027\n'
                                    '\n'
                                    'Extended Support: Until Hardware EOL\n'
                                    'Dec 31, 2030',
                         'replacement': 'PA-7500\nPA-5500'},
 ' PAN-PA-7000-LFC-A,': {'date': 'Dec 31, 2030',
                         'last_os': 'PAN-OS 11.2\n'
                                    '\n'
                                    'Standard Support: Until May 2, 2027\n'
                                    '\n'
                                    'Extended Support: Until Hardware EOL\n'
                                    'Dec 31, 2030',
                         'replacement': 'PA-7500\nPA-5500'},
 ' PAN-PA-7000-LFC-A-SYS-UPG': {'date': 'Dec 31, 2030',
                                'last_os': 'PAN-OS 11.2\n'
                                           '\n'
                                           'Standard Support: Until May 2, '
                                           '2027\n'
                                           '\n'
                                           'Extended Support: Until Hardware '
                                           'EOL\n'
                                           'Dec 31, 2030',
                                'replacement': 'PA-7500\nPA-5500'},
 ' PAN-PA-7050-AC-SYS,': {'date': 'Dec 31, 2030',
                          'last_os': 'PAN-OS 11.2\n'
                                     '\n'
                                     'Standard Support: Until May 2, 2027\n'
                                     '\n'
                                     'Extended Support: Until Hardware EOL\n'
                                     'Dec 31, 2030',
                          'replacement': 'PA-7500\nPA-5500'},
 ' PAN-PA-7050-DC-SYS,': {'date': 'Dec 31, 2030',
                          'last_os': 'PAN-OS 11.2\n'
                                     '\n'
                                     'Standard Support: Until May 2, 2027\n'
                                     '\n'
                                     'Extended Support: Until Hardware EOL\n'
                                     'Dec 31, 2030',
                          'replacement': 'PA-7500\nPA-5500'},
 ' PAN-PA-7050-SMC-B,': {'date': 'Dec 31, 2030',
                         'last_os': 'PAN-OS 11.2\n'
                                    '\n'
                                    'Standard Support: Until May 2, 2027\n'
                                    '\n'
                                    'Extended Support: Until Hardware EOL\n'
                                    'Dec 31, 2030',
                         'replacement': 'PA-7500\nPA-5500'},
 ' PAN-PA-7050-SMC-B-SYS-UPG,': {'date': 'Dec 31, 2030',
                                 'last_os': 'PAN-OS 11.2\n'
                                            '\n'
                                            'Standard Support: Until May 2, '
                                            '2027\n'
                                            '\n'
                                            'Extended Support: Until Hardware '
                                            'EOL\n'
                                            'Dec 31, 2030',
                                 'replacement': 'PA-7500\nPA-5500'},
 ' PAN-PA-7080-AC-SYS,': {'date': 'Dec 31, 2030',
                          'last_os': 'PAN-OS 11.2\n'
                                     '\n'
                                     'Standard Support: Until May 2, 2027\n'
                                     '\n'
                                     'Extended Support: Until Hardware EOL\n'
                                     'Dec 31, 2030',
                          'replacement': 'PA-7500\nPA-5500'},
 ' PAN-PA-7080-DC-SYS,': {'date': 'Dec 31, 2030',
                          'last_os': 'PAN-OS 11.2\n'
                                     '\n'
                                     'Standard Support: Until May 2, 2027\n'
                                     '\n'
                                     'Extended Support: Until Hardware EOL\n'
                                     'Dec 31, 2030',
                          'replacement': 'PA-7500\nPA-5500'},
 ' PAN-PA-7080-SMC-B,': {'date': 'Dec 31, 2030',
                         'last_os': 'PAN-OS 11.2\n'
                                    '\n'
                                    'Standard Support: Until May 2, 2027\n'
                                    '\n'
                                    'Extended Support: Until Hardware EOL\n'
                                    'Dec 31, 2030',
                         'replacement': 'PA-7500\nPA-5500'},
 ' PAN-PA-7080-SMC-B-SYS-UPG,': {'date': 'Dec 31, 2030',
                                 'last_os': 'PAN-OS 11.2\n'
                                            '\n'
                                            'Standard Support: Until May 2, '
                                            '2027\n'
                                            '\n'
                                            'Extended Support: Until Hardware '
                                            'EOL\n'
                                            'Dec 31, 2030',
                                 'replacement': 'PA-7500\nPA-5500'},
 'D-1000': {'date': 'December 31, 2020 (EOL)',
            'last_os': 'Magna 3.9 (EOL)',
            'replacement': ''},
 'D-300': {'date': 'December 31, 2020 (EOL)',
           'last_os': 'Magna 3.9 (EOL)',
           'replacement': ''},
 'D-500': {'date': 'December 31, 2020 (EOL)',
           'last_os': 'Magna 3.9 (EOL)',
           'replacement': ''},
 'ION 1200-C-NA': {'date': 'Aug 31, 2031',
                   'last_os': '6.8.x',
                   'replacement': 'ION 1200-C5G-WW (for ION 1200 products)\n'
                                  'ION 1200-S-C5G-WW (for ION 1200-S '
                                  'products)'},
 'ION 1200-C-ROW': {'date': 'Aug 31, 2031',
                    'last_os': '6.8.x',
                    'replacement': 'ION 1200-C5G-WW (for ION 1200 products)\n'
                                   'ION 1200-S-C5G-WW (for ION 1200-S '
                                   'products)'},
 'ION 1200-C5G-EXP': {'date': 'Aug 31, 2031',
                      'last_os': '6.8.x',
                      'replacement': 'ION 1200-C5G-WW (for ION 1200 products)\n'
                                     'ION 1200-S-C5G-WW (for ION 1200-S '
                                     'products)'},
 'ION 1200-S-C-NA': {'date': 'Aug 31, 2031',
                     'last_os': '6.8.x',
                     'replacement': 'ION 1200-C5G-WW (for ION 1200 products)\n'
                                    'ION 1200-S-C5G-WW (for ION 1200-S '
                                    'products)'},
 'ION 1200-S-C-ROW': {'date': 'Aug 31, 2031',
                      'last_os': '6.8.x',
                      'replacement': 'ION 1200-C5G-WW (for ION 1200 products)\n'
                                     'ION 1200-S-C5G-WW (for ION 1200-S '
                                     'products)'},
 'K2-Series': {'date': 'February 28, 2026 (EOL)',
               'last_os': 'PAN-OS 10.1 (EOL)',
               'replacement': 'PA-5445\nPA-7500'},
 'LightCyber Magna Detector': {'date': 'December 31, 2020 (EOL)',
                               'last_os': 'Magna 3.9 (EOL)',
                               'replacement': ''},
 'LightCyber Magna Probe': {'date': 'December 31, 2020 (EOL)',
                            'last_os': 'Magna 3.9 (EOL)',
                            'replacement': ''},
 'P-50T': {'date': 'December 31, 2020 (EOL)',
           'last_os': 'Magna 3.9 (EOL)',
           'replacement': ''},
 'PA-2000 Series': {'date': 'April 30, 2020 (EOL)',
                    'last_os': 'PAN-OS 7.1 (EOL)',
                    'replacement': 'PA-1400 Series'},
 'PA-2020': {'date': 'April 30, 2020 (EOL)',
             'last_os': 'PAN-OS 7.1 (EOL)',
             'replacement': 'PA-1400 Series'},
 'PA-2050': {'date': 'April 30, 2020 (EOL)',
             'last_os': 'PAN-OS 7.1 (EOL)',
             'replacement': 'PA-1400 Series'},
 'PA-3000 Series': {'date': 'October 31, 2024 (EOL)',
                    'last_os': 'PAN-OS 9.1 (EOL)',
                    'replacement': 'PA-3400 Series'},
 'PA-3020': {'date': 'October 31, 2024 (EOL)',
             'last_os': 'PAN-OS 9.1 (EOL)',
             'replacement': 'PA-3400 Series'},
 'PA-3050': {'date': 'October 31, 2024 (EOL)',
             'last_os': 'PAN-OS 9.1 (EOL)',
             'replacement': 'PA-3400 Series'},
 'PA-3060': {'date': 'October 31, 2024 (EOL)',
             'last_os': 'PAN-OS 9.1 (EOL)',
             'replacement': 'PA-3400 Series'},
 'PA-3200 Series': {'date': 'August 31, 2028',
                    'last_os': 'PAN-OS 11.1\n'
                               '\n'
                               'Standard Support: Until May 3, 2027\n'
                               '\n'
                               'Extended Support: Until Hardware EOL\n'
                               'August 31, 2028',
                    'replacement': 'PA-3400 Series'},
 'PA-3220': {'date': 'August 31, 2028',
             'last_os': 'PAN-OS 11.1\n'
                        '\n'
                        'Standard Support: Until May 3, 2027\n'
                        '\n'
                        'Extended Support: Until Hardware EOL\n'
                        'August 31, 2028',
             'replacement': 'PA-3400 Series'},
 'PA-3220-ZTP': {'date': 'August 31, 2028',
                 'last_os': 'PAN-OS 11.1\n'
                            '\n'
                            'Standard Support: Until May 3, 2027\n'
                            '\n'
                            'Extended Support: Until Hardware EOL\n'
                            'August 31, 2028',
                 'replacement': 'PA-3400 Series'},
 'PA-3250': {'date': 'August 31, 2028',
             'last_os': 'PAN-OS 11.1\n'
                        '\n'
                        'Standard Support: Until May 3, 2027\n'
                        '\n'
                        'Extended Support: Until Hardware EOL\n'
                        'August 31, 2028',
             'replacement': 'PA-3400 Series'},
 'PA-3250-ZTP': {'date': 'August 31, 2028',
                 'last_os': 'PAN-OS 11.1\n'
                            '\n'
                            'Standard Support: Until May 3, 2027\n'
                            '\n'
                            'Extended Support: Until Hardware EOL\n'
                            'August 31, 2028',
                 'replacement': 'PA-3400 Series'},
 'PA-3260': {'date': 'August 31, 2028',
             'last_os': 'PAN-OS 11.1\n'
                        '\n'
                        'Standard Support: Until May 3, 2027\n'
                        '\n'
                        'Extended Support: Until Hardware EOL\n'
                        'August 31, 2028',
             'replacement': 'PA-3400 Series'},
 'PA-3260-ZTP': {'date': 'August 31, 2028',
                 'last_os': 'PAN-OS 11.1\n'
                            '\n'
                            'Standard Support: Until May 3, 2027\n'
                            '\n'
                            'Extended Support: Until Hardware EOL\n'
                            'August 31, 2028',
                 'replacement': 'PA-3400 Series'},
 'PA-4000 Series': {'date': 'April 30, 2019 (EOL)',
                    'last_os': 'PAN-OS 7.1 (EOL)',
                    'replacement': 'PA-1400 Series'},
 'PA-4020': {'date': 'April 30, 2019 (EOL)',
             'last_os': 'PAN-OS 7.1 (EOL)',
             'replacement': 'PA-1400 Series'},
 'PA-4050': {'date': 'April 30, 2019 (EOL)',
             'last_os': 'PAN-OS 7.1 (EOL)',
             'replacement': 'PA-1400 Series'},
 'PA-4060': {'date': 'April 30, 2019 (EOL)',
             'last_os': 'PAN-OS 7.1 (EOL)',
             'replacement': 'PA-1400 Series'},
 'PA-5000 Series': {'date': 'January 31, 2024 (EOL)',
                    'last_os': 'PAN-OS 8.1 (EOL)',
                    'replacement': 'PA-5400 Series,\nPA-5500 Series'},
 'PA-5020': {'date': 'January 31, 2024 (EOL)',
             'last_os': 'PAN-OS 8.1 (EOL)',
             'replacement': 'PA-5400 Series,\nPA-5500 Series'},
 'PA-5050': {'date': 'January 31, 2024 (EOL)',
             'last_os': 'PAN-OS 8.1 (EOL)',
             'replacement': 'PA-5400 Series,\nPA-5500 Series'},
 'PA-5060': {'date': 'January 31, 2024 (EOL)',
             'last_os': 'PAN-OS 8.1 (EOL)',
             'replacement': 'PA-5400 Series,\nPA-5500 Series'},
 'PA-5200 Series': {'date': 'August 31, 2028',
                    'last_os': 'PAN-OS 11.2\n'
                               '\n'
                               'Standard Support: Until May 2, 2027\n'
                               '\n'
                               'Extended Support: Until Hardware EOL\n'
                               'August 31, 2028\n'
                               '\n'
                               'Note: PANOS 11.1 will also receive extended '
                               'support on PA-5200 until August 31, 2028',
                    'replacement': 'PA-5400 Series,\nPA-5500 Series'},
 'PA-5220': {'date': 'August 31, 2028',
             'last_os': 'PAN-OS 11.2\n'
                        '\n'
                        'Standard Support: Until May 2, 2027\n'
                        '\n'
                        'Extended Support: Until Hardware EOL\n'
                        'August 31, 2028\n'
                        '\n'
                        'Note: PANOS 11.1 will also receive extended support '
                        'on PA-5200 until August 31, 2028',
             'replacement': 'PA-5400 Series,\nPA-5500 Series'},
 'PA-5250': {'date': 'August 31, 2028',
             'last_os': 'PAN-OS 11.2\n'
                        '\n'
                        'Standard Support: Until May 2, 2027\n'
                        '\n'
                        'Extended Support: Until Hardware EOL\n'
                        'August 31, 2028\n'
                        '\n'
                        'Note: PANOS 11.1 will also receive extended support '
                        'on PA-5200 until August 31, 2028',
             'replacement': 'PA-5400 Series,\nPA-5500 Series'},
 'PA-5260': {'date': 'August 31, 2028',
             'last_os': 'PAN-OS 11.2\n'
                        '\n'
                        'Standard Support: Until May 2, 2027\n'
                        '\n'
                        'Extended Support: Until Hardware EOL\n'
                        'August 31, 2028\n'
                        '\n'
                        'Note: PANOS 11.1 will also receive extended support '
                        'on PA-5200 until August 31, 2028',
             'replacement': 'PA-5400 Series,\nPA-5500 Series'},
 'PA-5280': {'date': 'August 31, 2028',
             'last_os': 'PAN-OS 11.2\n'
                        '\n'
                        'Standard Support: Until May 2, 2027\n'
                        '\n'
                        'Extended Support: Until Hardware EOL\n'
                        'August 31, 2028\n'
                        '\n'
                        'Note: PANOS 11.1 will also receive extended support '
                        'on PA-5200 until August 31, 2028',
             'replacement': 'PA-5400 Series,\nPA-5500 Series'},
 'PA-5280-K2': {'date': 'February 28, 2026 (EOL)',
                'last_os': 'PAN-OS 10.1 (EOL)',
                'replacement': 'PA-5445\nPA-7500'},
 'PA-5450 Series': {'date': 'Nov 21, 2031',
                    'last_os': 'PAN-OS 12.2\n'
                               '\n'
                               'Standard Support:\n'
                               'Until July 30th, 2029\n'
                               '\n'
                               'Extended Support:\n'
                               'Until Hardware EOL\n'
                               'Nov 21, 2031',
                    'replacement': 'PA-5500 Series'},
 'PA-7000 Series': {'date': 'Dec 31, 2030',
                    'last_os': 'PAN-OS 11.2\n'
                               '\n'
                               'Standard Support: Until May 2, 2027\n'
                               '\n'
                               'Extended Support: Until Hardware EOL\n'
                               'Dec 31, 2030',
                    'replacement': 'PA-7500\nPA-5500'},
 'PA-7000-20G-NPC': {'date': 'January 31, 2024 (EOL)',
                     'last_os': 'PAN-OS 10.0 (EOL)',
                     'replacement': 'PA-7000-100G-NPC-A\nPA-7000-DPC-A'},
 'PA-7000-20GQ-NPC': {'date': 'January 31, 2024 (EOL)',
                      'last_os': 'PAN-OS 10.0 (EOL)',
                      'replacement': 'PA-7000-100G-NPC-A\nPA-7000-DPC-A'},
 'PA-7000-20GQXM-NPC': {'date': 'May 8, 2026 (EOL)',
                        'last_os': 'PAN-OS 10.1 (EOL)',
                        'replacement': 'PA-7000-100G-NPC-A\nPA-7000-DPC-A'},
 'PA-7000-20GXM-NPC': {'date': 'May 8, 2026 (EOL)',
                       'last_os': 'PAN-OS 10.1 (EOL)',
                       'replacement': 'PA-7000-100G-NPC-A\nPA-7000-DPC-A'},
 'PA-7000-LPC': {'date': 'February 28, 2026 (EOL)',
                 'last_os': 'PAN-OS 10.1 (EOL)',
                 'replacement': 'PA-7050-SMC-B\nPA-7080-SMC-B\nPA-7000-LFC'},
 'PA-7050-K2': {'date': 'February 28, 2026 (EOL)',
                'last_os': 'PAN-OS 10.1 (EOL)',
                'replacement': 'PA-5445\nPA-7500'},
 'PA-7050-SMC': {'date': 'February 28, 2026 (EOL)',
                 'last_os': 'PAN-OS 10.1 (EOL)',
                 'replacement': 'PA-7050-SMC-B\nPA-7080-SMC-B\nPA-7000-LFC'},
 'PA-7080-K2': {'date': 'February 28, 2026 (EOL)',
                'last_os': 'PAN-OS 10.1 (EOL)',
                'replacement': 'PA-5445\nPA-7500'},
 'PA-7080-SMC': {'date': 'February 28, 2026 (EOL)',
                 'last_os': 'PAN-OS 10.1 (EOL)',
                 'replacement': 'PA-7050-SMC-B\nPA-7080-SMC-B\nPA-7000-LFC'},
 'PA-800 Series': {'date': 'August 31, 2029',
                   'last_os': 'PAN-OS 11.1\n'
                              '\n'
                              'Standard Support: Until May 3, 2027\n'
                              '\n'
                              'Extended Support: Until Hardware EOL\n'
                              'Aug 31, 2029',
                   'replacement': 'PA-1400 Series'},
 'PA-820': {'date': 'August 31, 2029',
            'last_os': 'PAN-OS 11.1\n'
                       '\n'
                       'Standard Support: Until May 3, 2027\n'
                       '\n'
                       'Extended Support: Until Hardware EOL\n'
                       'Aug 31, 2029',
            'replacement': 'PA-1400 Series'},
 'PA-820-ZTP': {'date': 'August 31, 2029',
                'last_os': 'PAN-OS 11.1\n'
                           '\n'
                           'Standard Support: Until May 3, 2027\n'
                           '\n'
                           'Extended Support: Until Hardware EOL\n'
                           'Aug 31, 2029',
                'replacement': 'PA-1400 Series'},
 'PA-850': {'date': 'August 31, 2029',
            'last_os': 'PAN-OS 11.1\n'
                       '\n'
                       'Standard Support: Until May 3, 2027\n'
                       '\n'
                       'Extended Support: Until Hardware EOL\n'
                       'Aug 31, 2029',
            'replacement': 'PA-1400 Series'},
 'PA-850-ZTP': {'date': 'August 31, 2029',
                'last_os': 'PAN-OS 11.1\n'
                           '\n'
                           'Standard Support: Until May 3, 2027\n'
                           '\n'
                           'Extended Support: Until Hardware EOL\n'
                           'Aug 31, 2029',
                'replacement': 'PA-1400 Series'},
 'PAN-E1.S-4TB': {'date': 'Nov 21, 2031',
                  'last_os': 'PAN-OS 12.2\n'
                             '\n'
                             'Standard Support:\n'
                             'Until July 30th, 2029\n'
                             '\n'
                             'Extended Support:\n'
                             'Until Hardware EOL\n'
                             'Nov 21, 2031',
                  'replacement': 'PA-5500 Series'},
 'PAN-PA-410': {'date': 'Mar 21, 2032',
                'last_os': 'PAN-OS 12.1\n'
                           '\n'
                           'Standard Support:\n'
                           'August 28, 2028\n'
                           '\n'
                           'Extended Support:\n'
                           'Until Hardware EOL\n'
                           'Mar 21, 2032',
                'replacement': 'PA-500 Series'},
 'PAN-PA-415': {'date': 'Mar 21, 2032',
                'last_os': 'PAN-OS 12.1\n'
                           '\n'
                           'Standard Support:\n'
                           'August 28, 2028\n'
                           '\n'
                           'Extended Support:\n'
                           'Until Hardware EOL\n'
                           'Mar 21, 2032',
                'replacement': 'PA-500 Series'},
 'PAN-PA-440': {'date': 'Mar 21, 2032',
                'last_os': 'PAN-OS 12.2\n'
                           '\n'
                           'Standard Support:\n'
                           'July 30, 2029\n'
                           '\n'
                           'Extended Support:\n'
                           'Until Hardware EOL\n'
                           'Mar 21, 2032',
                'replacement': 'PA-500 Series'},
 'PAN-PA-445': {'date': 'Mar 21, 2032',
                'last_os': 'PAN-OS 12.2\n'
                           '\n'
                           'Standard Support:\n'
                           'July 30, 2029\n'
                           '\n'
                           'Extended Support:\n'
                           'Until Hardware EOL\n'
                           'Mar 21, 2032',
                'replacement': 'PA-500 Series'},
 'PAN-PA-450': {'date': 'Mar 21, 2032',
                'last_os': 'PAN-OS 12.2\n'
                           '\n'
                           'Standard Support:\n'
                           'July 30, 2029\n'
                           '\n'
                           'Extended Support:\n'
                           'Until Hardware EOL\n'
                           'Mar 21, 2032',
                'replacement': 'PA-500 Series'},
 'PAN-PA-455': {'date': 'Mar 21, 2032',
                'last_os': 'PAN-OS 12.2\n'
                           '\n'
                           'Standard Support:\n'
                           'July 30, 2029\n'
                           '\n'
                           'Extended Support:\n'
                           'Until Hardware EOL\n'
                           'Mar 21, 2032',
                'replacement': 'PA-500 Series'},
 'PAN-PA-460': {'date': 'Mar 21, 2032',
                'last_os': 'PAN-OS 12.2\n'
                           '\n'
                           'Standard Support:\n'
                           'July 30, 2029\n'
                           '\n'
                           'Extended Support:\n'
                           'Until Hardware EOL\n'
                           'Mar 21, 2032',
                'replacement': 'PA-500 Series'},
 'PAN-PA-5400-DPC-A': {'date': 'Nov 21, 2031',
                       'last_os': 'PAN-OS 12.2\n'
                                  '\n'
                                  'Standard Support:\n'
                                  'Until July 30th, 2029\n'
                                  '\n'
                                  'Extended Support:\n'
                                  'Until Hardware EOL\n'
                                  'Nov 21, 2031',
                       'replacement': 'PA-5500 Series'},
 'PAN-PA-5400-MPC-A': {'date': 'Nov 21, 2031',
                       'last_os': 'PAN-OS 12.2\n'
                                  '\n'
                                  'Standard Support:\n'
                                  'Until July 30th, 2029\n'
                                  '\n'
                                  'Extended Support:\n'
                                  'Until Hardware EOL\n'
                                  'Nov 21, 2031',
                       'replacement': 'PA-5500 Series'},
 'PAN-PA-5400-NC-A': {'date': 'Nov 21, 2031',
                      'last_os': 'PAN-OS 12.2\n'
                                 '\n'
                                 'Standard Support:\n'
                                 'Until July 30th, 2029\n'
                                 '\n'
                                 'Extended Support:\n'
                                 'Until Hardware EOL\n'
                                 'Nov 21, 2031',
                      'replacement': 'PA-5500 Series'},
 'PAN-PA-5450-AC-SYS': {'date': 'Nov 21, 2031',
                        'last_os': 'PAN-OS 12.2\n'
                                   '\n'
                                   'Standard Support:\n'
                                   'Until July 30th, 2029\n'
                                   '\n'
                                   'Extended Support:\n'
                                   'Until Hardware EOL\n'
                                   'Nov 21, 2031',
                        'replacement': 'PA-5500 Series'},
 'PAN-PA-5450-DC-SYS': {'date': 'Nov 21, 2031',
                        'last_os': 'PAN-OS 12.2\n'
                                   '\n'
                                   'Standard Support:\n'
                                   'Until July 30th, 2029\n'
                                   '\n'
                                   'Extended Support:\n'
                                   'Until Hardware EOL\n'
                                   'Nov 21, 2031',
                        'replacement': 'PA-5500 Series'},
 'PAN-PA-7000-100G-NPC-A,': {'date': 'Dec 31, 2030',
                             'last_os': 'PAN-OS 11.2\n'
                                        '\n'
                                        'Standard Support: Until May 2, 2027\n'
                                        '\n'
                                        'Extended Support: Until Hardware EOL\n'
                                        'Dec 31, 2030',
                             'replacement': 'PA-7500\nPA-5500'},
 'PAN-PWR-2200W-AC': {'date': 'Nov 21, 2031',
                      'last_os': 'PAN-OS 12.2\n'
                                 '\n'
                                 'Standard Support:\n'
                                 'Until July 30th, 2029\n'
                                 '\n'
                                 'Extended Support:\n'
                                 'Until Hardware EOL\n'
                                 'Nov 21, 2031',
                      'replacement': 'PA-5500 Series'},
 'PAN-PWR-2200W-DC': {'date': 'Nov 21, 2031',
                      'last_os': 'PAN-OS 12.2\n'
                                 '\n'
                                 'Standard Support:\n'
                                 'Until July 30th, 2029\n'
                                 '\n'
                                 'Extended Support:\n'
                                 'Until Hardware EOL\n'
                                 'Nov 21, 2031',
                      'replacement': 'PA-5500 Series'}}
```
