import pikepdf
import os
import sys
import time
 
 
def try_password(pdf_path, password):
    """Try a single password against a PDF. Returns True if it works."""
    try:
        with pikepdf.open(pdf_path, password=password):
            return True
    except pikepdf.PasswordError:
        return False
    except Exception as e:
        # Other errors (corrupt file, etc.) - treat as failure but report once
        return False
 
 
def crack_pdf(pdf_path, wordlist_path, report_every=5000):
    """
    Attempt to crack a single PDF's password using the wordlist.
    Returns the found password, or None if exhausted.
    """
    if not os.path.isfile(pdf_path):
        print(f"[!] File not found: {pdf_path}")
        return None
 
    # First check if it's even encrypted / needs a password at all
    try:
        with pikepdf.open(pdf_path):
            print(f"[=] {pdf_path} has NO user password (opens freely).")
            print("    It may still have owner-password restrictions (print/copy/edit).")
            print("    Use the separate 'strip_restrictions.py' approach if needed.")
            return "(no password needed)"
    except pikepdf.PasswordError:
        pass  # Expected - it IS password protected, continue to crack it
    except Exception as e:
        print(f"[!] Could not open {pdf_path} at all: {e}")
        return None
 
    print(f"[*] Cracking: {pdf_path}")
    start = time.time()
    count = 0
 
    with open(wordlist_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            password = line.rstrip("\n").rstrip("\r")
            if not password:
                continue
            count += 1
 
            if try_password(pdf_path, password):
                elapsed = time.time() - start
                print(f"[+] SUCCESS: '{pdf_path}'")
                print(f"    Password: {password}")
                print(f"    Tried {count} passwords in {elapsed:.1f}s")
                return password
 
            if count % report_every == 0:
                elapsed = time.time() - start
                rate = count / elapsed if elapsed > 0 else 0
                print(f"    ... tried {count} passwords ({rate:.0f}/sec), still going")
 
    elapsed = time.time() - start
    print(f"[-] FAILED: '{pdf_path}' - exhausted {count} passwords in {elapsed:.1f}s")
    print("    Try a different wordlist, or check if it's an AES-256 PDF (slower to crack,")
    print("    consider hashcat/John with GPU acceleration instead for that case).")
    return None
 
 
def main():
    print("=" * 60)
    print("PDF Password Cracker (wordlist-based)")
    print("=" * 60)
 
    wordlist_path = input("\nPath to wordlist (e.g. rockyou.txt): ").strip().strip('"')
    if not os.path.isfile(wordlist_path):
        print(f"[!] Wordlist not found at: {wordlist_path}")
        sys.exit(1)
 
    pdf_input = input(
        "Path(s) to PDF file(s) - comma-separated if more than one: "
    ).strip()
    pdf_paths = [p.strip().strip('"') for p in pdf_input.split(",") if p.strip()]
 
    if not pdf_paths:
        print("[!] No PDF paths provided.")
        sys.exit(1)
 
    results = {}
    for pdf_path in pdf_paths:
        print()
        result = crack_pdf(pdf_path, wordlist_path)
        results[pdf_path] = result
 
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    for pdf_path, result in results.items():
        if result:
            print(f"  {pdf_path}  ->  {result}")
        else:
            print(f"  {pdf_path}  ->  NOT CRACKED")
 
 
if __name__ == "__main__":
    main()