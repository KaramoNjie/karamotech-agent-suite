#!/bin/bash
# Check which security tools are installed

GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

ok=0; missing=0

check() {
  local tool=$1
  local category=$2
  if command -v "$tool" &>/dev/null; then
    echo -e "${GREEN}✓${NC} $tool"
    ((ok++))
  else
    echo -e "${RED}✗${NC} $tool  ${YELLOW}($category)${NC}"
    ((missing++))
  fi
}

echo "══ Reconnaissance ══"
check nmap "recon"
check masscan "recon"
check subfinder "recon: go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest"
check amass "recon: apt install amass"
check httpx "recon: go install github.com/projectdiscovery/httpx/cmd/httpx@latest"
check dnsx "recon: go install github.com/projectdiscovery/dnsx/cmd/dnsx@latest"
check theHarvester "recon: apt install theHarvester"
check recon-ng "recon: apt install recon-ng"

echo ""
echo "══ Web Testing ══"
check ffuf "web: apt install ffuf"
check gobuster "web: apt install gobuster"
check feroxbuster "web: apt install feroxbuster"
check nikto "web: apt install nikto"
check sqlmap "web: apt install sqlmap"
check nuclei "web: go install github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest"
check wfuzz "web: apt install wfuzz"
check katana "web: go install github.com/projectdiscovery/katana/cmd/katana@latest"

echo ""
echo "══ Exploitation ══"
check msfconsole "msf: apt install metasploit-framework"
check msfvenom "msf: apt install metasploit-framework"
check searchsploit "exploitdb: apt install exploitdb"

echo ""
echo "══ Password Attacks ══"
check hydra "pass: apt install hydra"
check hashcat "pass: apt install hashcat"
check john "pass: apt install john"
check medusa "pass: apt install medusa"

echo ""
echo "══ Active Directory ══"
check crackmapexec "AD: apt install crackmapexec"
check bloodhound-python "AD: pip3 install bloodhound"
check impacket-scripts "AD: apt install impacket-scripts"
check evil-winrm "AD: apt install evil-winrm"

echo ""
echo "══ MITM / Network ══"
check responder "mitm: apt install responder"
check bettercap "mitm: apt install bettercap"
check tcpdump "network: apt install tcpdump"
check wireshark "network: apt install wireshark"
check tshark "network: apt install tshark"

echo ""
echo "══ Wireless ══"
check aircrack-ng "wireless: apt install aircrack-ng"
check airmon-ng "wireless: apt install aircrack-ng"
check airodump-ng "wireless: apt install aircrack-ng"
check hcxdumptool "wireless: apt install hcxdumptool"

echo ""
echo "══ Reverse Engineering ══"
check binwalk "RE: apt install binwalk"
check radare2 "RE: apt install radare2"
check gdb "RE: apt install gdb"
check strings "RE: apt install binutils"
check ghidra "RE: Download from ghidra-sre.org"

echo ""
echo "══ Forensics ══"
check volatility3 "forensics: apt install volatility3"
check autopsy "forensics: apt install autopsy"
check foremost "forensics: apt install foremost"

echo ""
echo "══ Mobile ══"
check apktool "mobile: apt install apktool"
check jadx "mobile: apt install jadx"
check frida "mobile: pip3 install frida-tools"
check adb "mobile: apt install adb"

echo ""
echo "══ Summary ══"
echo -e "${GREEN}Installed: $ok${NC}  ${RED}Missing: $missing${NC}"
echo ""
echo "To install missing tools: bash install_kali_tools.sh"
echo "For full Kali: sudo apt install kali-linux-default"
