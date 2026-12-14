"""
Ribbon Injector for PRO/II Export Excel Workbooks
================================================

Injects custom ribbon XML (customUI14) into .xlsm workbook files without requiring COM.
Uses pure Python zipfile manipulation to patch the Office Open XML structure.

Usage:
    from ribbon_injector import inject_ribbon
    inject_ribbon("path/to/workbook.xlsm", "path/to/ribbon_customUI.xml")
"""

import zipfile
import os
import re
import tempfile
import shutil
from pathlib import Path


def _ribbon_already_injected(xlsm_path: str) -> bool:
    """
    Quick check: peek inside the ZIP to see if the ribbon is fully present
    (XML + relationship file for images). If either is missing, re-inject.
    """
    try:
        with zipfile.ZipFile(xlsm_path, 'r') as zf:
            names = zf.namelist()
            if 'customUI/customUI14.xml' not in names:
                return False
            # Must also have the image rels file so icons actually appear
            if 'customUI/_rels/customUI14.xml.rels' not in names:
                return False
            ribbon_xml = zf.read('customUI/customUI14.xml').decode('utf-8', errors='replace')
            # Require expected schema markers so old broken XML gets re-injected
            if 'xmlns:mso=' not in ribbon_xml:
                return False
            if 'image="arrow_x2"' not in ribbon_xml:
                return False
            if '_rels/.rels' in names:
                rels_content = zf.read('_rels/.rels').decode('utf-8', errors='replace')
                if 'customUI/customUI14.xml' not in rels_content:
                    return False
            return True
    except Exception:
        return False


def inject_ribbon(xlsm_path: str, ribbon_xml_path: str, log_callback=None) -> bool:
    """
    Inject custom ribbon (customUI14) into an existing .xlsm workbook.

    Skips injection (no-op) if the ribbon is already present, which makes it
    safe to call on every export even when appending a second case to an
    existing workbook.
    
    Args:
        xlsm_path: Path to the .xlsm file to modify
        ribbon_xml_path: Path to the ribbon_customUI.xml file to inject
        log_callback: Optional function for logging progress messages
        
    Returns:
        True if injection successful (or already present), False on error
    """
    
    def log_msg(msg: str):
        """Log message if callback provided"""
        if log_callback:
            log_callback(msg)
    
    try:
        # Validate inputs
        if not os.path.exists(xlsm_path):
            log_msg(f"Error: .xlsm file not found: {xlsm_path}")
            return False
        
        if not os.path.exists(ribbon_xml_path):
            log_msg(f"Error: Ribbon XML file not found: {ribbon_xml_path}")
            return False
        
        if not xlsm_path.endswith('.xlsm'):
            log_msg(f"Warning: File does not have .xlsm extension: {xlsm_path}")

        # Skip full injection if ribbon is already present (e.g. second case appended to workbook)
        if _ribbon_already_injected(xlsm_path):
            log_msg("✓ Ribbon already present in workbook — skipping re-injection.")
            return True

        log_msg(f"Reading ribbon XML from {os.path.basename(ribbon_xml_path)}...")
        with open(ribbon_xml_path, 'r', encoding='utf-8') as f:
            ribbon_xml_content = f.read()
        
        # Create temporary directory for extraction
        temp_dir = tempfile.mkdtemp()
        temp_xlsm = os.path.join(temp_dir, "temp.xlsm")
        
        try:
            log_msg("Extracting .xlsm (ZIP) archive...")
            
            # Copy original to temp location
            shutil.copy2(xlsm_path, temp_xlsm)
            
            # Extract all files
            extract_dir = os.path.join(temp_dir, "extracted")
            os.makedirs(extract_dir, exist_ok=True)
            
            with zipfile.ZipFile(temp_xlsm, 'r') as zip_ref:
                zip_ref.extractall(extract_dir)
            
            log_msg("Injecting ribbon XML into archive...")
            
            # Create customUI directory if it doesn't exist
            customui_dir = os.path.join(extract_dir, "customUI")
            os.makedirs(customui_dir, exist_ok=True)
            
            # Write ribbon XML
            ribbon_target = os.path.join(customui_dir, "customUI14.xml")
            with open(ribbon_target, 'w', encoding='utf-8') as f:
                f.write(ribbon_xml_content)
            
            # Copy custom images into customUI/images/
            images_dir = os.path.join(customui_dir, "images")
            os.makedirs(images_dir, exist_ok=True)
            assets_dir = os.path.dirname(ribbon_xml_path)
            image_rels = []  # [(relationship_id, filename), ...]
            for img_name in ["arrow_x2.png"]:
                src_img = os.path.join(assets_dir, img_name)
                if os.path.exists(src_img):
                    shutil.copy2(src_img, os.path.join(images_dir, img_name))
                    rel_id = os.path.splitext(img_name)[0]
                    image_rels.append((rel_id, img_name))
                    log_msg(f"Embedded custom image: {img_name}")
                else:
                    log_msg(f"Warning: custom image not found: {src_img}")

            # Write customUI/_rels/customUI14.xml.rels so Office resolves image="..." references
            if image_rels:
                customui_rels_dir = os.path.join(customui_dir, "_rels")
                os.makedirs(customui_rels_dir, exist_ok=True)
                customui_rels_path = os.path.join(customui_rels_dir, "customUI14.xml.rels")
                rel_entries = "\n".join(
                    f'  <Relationship Id="{rid}"'
                    f' Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"'
                    f' Target="images/{fname}"/>'
                    for rid, fname in image_rels
                )
                customui_rels_content = (
                    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
                    f'{rel_entries}\n'
                    '</Relationships>'
                )
                with open(customui_rels_path, 'w', encoding='utf-8') as f:
                    f.write(customui_rels_content)
                log_msg(f"Written customUI/_rels/customUI14.xml.rels with {len(image_rels)} image relationship(s)")
            
            log_msg("Updating [Content_Types].xml to register ribbon parts...")

            # Patch [Content_Types].xml to declare customUI content type
            ct_path = os.path.join(extract_dir, "[Content_Types].xml")
            if os.path.exists(ct_path):
                try:
                    _patch_content_types(ct_path, log_callback=log_msg)
                except Exception as e:
                    log_msg(f"Warning: Could not update [Content_Types].xml: {e}")
            else:
                log_msg(f"Warning: [Content_Types].xml not found at {ct_path}")

            log_msg("Updating .rels file to register ribbon...")

            # Patch _rels/.rels to add customUI relationship
            rels_path = os.path.join(extract_dir, "_rels", ".rels")
            if os.path.exists(rels_path):
                try:
                    _patch_rels_file(rels_path, log_callback=log_msg)
                except Exception as e:
                    log_msg(f"Warning: Could not update .rels file: {e}")
                    log_msg("Ribbon may not be recognized by Excel.")
            else:
                log_msg(f"Warning: .rels file not found at {rels_path}")
            
            log_msg("Repackaging .xlsm file...")
            
            # Repackage as ZIP
            with zipfile.ZipFile(temp_xlsm, 'w', zipfile.ZIP_DEFLATED) as zip_ref:
                for root, dirs, files in os.walk(extract_dir):
                    for file in files:
                        file_path = os.path.join(root, file)
                        arcname = os.path.relpath(file_path, extract_dir)
                        zip_ref.write(file_path, arcname)
            
            log_msg("Replacing original file with modified version...")
            
            # Replace original file
            shutil.move(temp_xlsm, xlsm_path)
            
            log_msg("✓ Ribbon injection completed successfully!")
            return True
            
        finally:
            # Cleanup temp directory
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
    
    except Exception as e:
        log_msg(f"Error during ribbon injection: {e}")
        return False


def _patch_content_types(ct_path: str, log_callback=None) -> None:
    """
    Patch [Content_Types].xml to declare content types for customUI and image parts.

    Office Open XML requires every part in the ZIP to have a declared content type.
    Adding customUI/customUI14.xml and customUI/images/*.png without registering
    their types causes Excel to treat the archive as corrupt and offer to recover it.
    """
    def log_msg(msg: str):
        if log_callback:
            log_callback(msg)

    with open(ct_path, 'r', encoding='utf-8') as f:
        content = f.read()

    modified = False

    # Register customUI14.xml content type if not already present
    if 'customUI' not in content:
        override = '<Override PartName="/customUI/customUI14.xml" ContentType="application/xml"/>'
        content = content.replace('</Types>', f'  {override}\n</Types>')
        modified = True
        log_msg("Added customUI14.xml content type to [Content_Types].xml")

    # Register PNG Default if not already present
    if 'image/png' not in content and 'Extension="png"' not in content:
        default_png = '<Default Extension="png" ContentType="image/png"/>'
        content = content.replace('</Types>', f'  {default_png}\n</Types>')
        modified = True
        log_msg("Added PNG content type to [Content_Types].xml")

    if modified:
        with open(ct_path, 'w', encoding='utf-8') as f:
            f.write(content)


def _patch_rels_file(rels_path: str, log_callback=None) -> None:
    """
    Patch the .rels file to register the customUI14 relationship.

    Uses plain string manipulation to avoid xml.etree re-serialization, which
    can strip standalone="yes", change quote style, or alter namespace prefixes
    in ways that corrupt the file for Excel's strict XML parser.
    """
    def log_msg(msg: str):
        if log_callback:
            log_callback(msg)

    with open(rels_path, 'r', encoding='utf-8') as f:
        content = f.read()

    if 'customUI/customUI14.xml' in content:
        log_msg("customUI relationship already exists in .rels")
        return

    # Determine next rId number
    existing_ids = [int(m) for m in re.findall(r'Id="rId(\d+)"', content)]
    new_id = f'rId{max(existing_ids) + 1}' if existing_ids else 'rId1'

    new_rel = (
        f'  <Relationship Id="{new_id}"'
        f' Type="http://schemas.microsoft.com/office/2007/relationships/ui/extensibility"'
        f' Target="customUI/customUI14.xml"/>'
    )
    content = content.replace('</Relationships>', f'{new_rel}\n</Relationships>')

    with open(rels_path, 'w', encoding='utf-8') as f:
        f.write(content)

    log_msg(f"Added customUI relationship as {new_id}")


if __name__ == "__main__":
    # Example usage
    import sys
    
    if len(sys.argv) < 3:
        print("Usage: python ribbon_injector.py <xlsm_file> <ribbon_xml_file>")
        sys.exit(1)
    
    xlsm_file = sys.argv[1]
    ribbon_file = sys.argv[2]
    
    # Simple callback for console output
    def console_log(msg):
        print(f"[RIBBON] {msg}")
    
    success = inject_ribbon(xlsm_file, ribbon_file, log_callback=console_log)
    sys.exit(0 if success else 1)
