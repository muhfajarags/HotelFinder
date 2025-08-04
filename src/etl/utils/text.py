"""Text processing utilities for ETL pipeline."""

import re
from typing import Optional


def title_case_name(name: Optional[str]) -> Optional[str]:
    """
    Convert name to title case (capitalize first letter of each word).
    
    Args:
        name: Input string to convert
        
    Returns:
        Title-cased string or None if input is None
    """
    if not name or not isinstance(name, str):
        return name
    
    # Handle special cases and abbreviations
    special_words = {
        'daerah': 'Daerah',
        'khusus': 'Khusus',
        'istimewa': 'Istimewa',
        'yogyakarta': 'Yogyakarta',
        'jakarta': 'Jakarta',
        'bali': 'Bali',
        'jawa': 'Jawa',
        'sumatra': 'Sumatra',
        'sulawesi': 'Sulawesi',
        'kalimantan': 'Kalimantan',
        'papua': 'Papua',
        'maluku': 'Maluku',
        'nusa': 'Nusa',
        'tenggara': 'Tenggara',
        'barat': 'Barat',
        'timur': 'Timur',
        'selatan': 'Selatan',
        'utara': 'Utara',
        'tengah': 'Tengah',
        'pusat': 'Pusat',
        'kota': 'Kota',
        'kabupaten': 'Kabupaten',
        'kecamatan': 'Kecamatan',
        'desa': 'Desa',
        'kelurahan': 'Kelurahan',
        'provinsi': 'Provinsi',
        'negara': 'Negara',
        'indonesia': 'Indonesia'
    }
    
    # Convert to lowercase first
    name_lower = name.lower()
    
    # Apply special word replacements
    for word, replacement in special_words.items():
        name_lower = name_lower.replace(word, replacement)
    
    # Split by common separators and capitalize each word
    words = re.split(r'[\s\-_]+', name_lower)
    title_words = []
    
    for word in words:
        if word:
            # Handle words that might have been missed by special_words
            if word not in special_words.values():
                # Capitalize first letter, keep rest as is
                word = word.capitalize()
            title_words.append(word)
    
    return ' '.join(title_words) 