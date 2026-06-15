import os
import glob
import re

dir_path = r'c:\Users\patil\Desktop\NEO'
html_files = glob.glob(os.path.join(dir_path, '*.html'))

replacements = {
    'programs.html"><i class="fas fa-chevron-right"></i> Digital Schooling</a>': 'programs.html?filter=education"><i class="fas fa-chevron-right"></i> Digital Schooling</a>',
    'programs.html"><i class="fas fa-chevron-right"></i> Pediatric Care</a>': 'programs.html?filter=healthcare"><i class="fas fa-chevron-right"></i> Pediatric Care</a>',
    'programs.html"><i class="fas fa-chevron-right"></i> Clean Water Plants</a>': 'programs.html?filter=water"><i class="fas fa-chevron-right"></i> Clean Water Plants</a>',
    'programs.html"><i class="fas fa-chevron-right"></i> Nutrition Hubs</a>': 'programs.html?filter=hunger"><i class="fas fa-chevron-right"></i> Nutrition Hubs</a>',
    'programs.html"><i class="fas fa-chevron-right"></i> Agroforestry</a>': 'programs.html?filter=environment"><i class="fas fa-chevron-right"></i> Agroforestry</a>'
}

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    original = content
    # Replace varying spaces/newlines between attributes or tags
    # Wait, simple replace is easier because the string might have newlines in index.html as we saw earlier:
    # <li>
    #     <a href="programs.html" class="footer-link"
    #         ><i class="fas fa-chevron-right"></i> Digital Schooling</a
    #     >
    # </li>
    
    # We can just use re.sub with regex to handle whitespace
    
    content = re.sub(r'href="programs\.html"\s+class="footer-link"\s*>\s*<i class="fas fa-chevron-right"></i>\s*Digital Schooling', 
                     r'href="programs.html?filter=education" class="footer-link"><i class="fas fa-chevron-right"></i> Digital Schooling', content)
    content = re.sub(r'href="programs\.html"\s+class="footer-link"\s*>\s*<i class="fas fa-chevron-right"></i>\s*Pediatric Care', 
                     r'href="programs.html?filter=healthcare" class="footer-link"><i class="fas fa-chevron-right"></i> Pediatric Care', content)
    content = re.sub(r'href="programs\.html"\s+class="footer-link"\s*>\s*<i class="fas fa-chevron-right"></i>\s*Clean Water Plants', 
                     r'href="programs.html?filter=water" class="footer-link"><i class="fas fa-chevron-right"></i> Clean Water Plants', content)
    content = re.sub(r'href="programs\.html"\s+class="footer-link"\s*>\s*<i class="fas fa-chevron-right"></i>\s*Nutrition Hubs', 
                     r'href="programs.html?filter=hunger" class="footer-link"><i class="fas fa-chevron-right"></i> Nutrition Hubs', content)
    content = re.sub(r'href="programs\.html"\s+class="footer-link"\s*>\s*<i class="fas fa-chevron-right"></i>\s*Agroforestry', 
                     r'href="programs.html?filter=environment" class="footer-link"><i class="fas fa-chevron-right"></i> Agroforestry', content)

    if content != original:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'Updated {file}')

