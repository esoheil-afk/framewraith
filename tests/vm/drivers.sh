#!/usr/bin/env bash
# Looks up the driver for each chip in drivers.txt on the system it runs on, and
# whether that driver's firmware files are there. Changes nothing.
#   DRIVER ok|off|NONE  kind  name  driver  firmware there/listed
# "off" means the driver is there but a setting keeps it from starting by itself.
here="$(cd "$(dirname "$0")" && pwd)"
blocked=" $(modprobe --showconfig 2> /dev/null | awk '$1 == "blacklist" {print $2}' | sort -u | paste -sd' ') "
while IFS='|' read -r kind id name; do
    kind="${kind// /}"; id="${id// /}"; name="${name# }"
    [[ -n "$id" && "$kind" != \#* ]] || continue
    # Some drivers only list exact cards. The third part is the card's own number.
    IFS=: read -r vendor device card <<< "$id"
    vendor="${vendor^^}" device="${device^^}"
    case "$kind" in
        wifi)  alias="pci:v0000${vendor}d0000${device}sv00000000sd0000${card:-0000}bc02sc80i00" ;;
        cable) alias="pci:v0000${vendor}d0000${device}sv00000000sd00000000bc02sc00i00" ;;
        gpu)   alias="pci:v0000${vendor}d0000${device}sv00000000sd00000000bc03sc00i00" ;;
        usb)   alias="usb:v${vendor}p${device}d0000dc00dsc00dp00icFFiscFFip${card:-FF}in00" ;;
    esac
    drivers="$(modprobe --resolve-alias "$alias" 2> /dev/null | sort -u | paste -sd,)"
    # Broadcom's "wl" says yes to every Wi-Fi card, so it only counts for Broadcom.
    [[ "$vendor" == 14E4 ]] || drivers="$(tr , '\n' <<< "$drivers" | grep -vx wl | paste -sd,)"
    usable=""
    for driver in ${drivers//,/ }; do
        [[ "$blocked" == *" $driver "* ]] || usable+="$driver "
    done
    there=0 listed=0
    for driver in ${drivers//,/ }; do
        while read -r file; do
            [[ -n "$file" ]] || continue
            listed=$((listed + 1))
            if compgen -G "/usr/lib/firmware/$file*" > /dev/null; then there=$((there + 1)); fi
        done < <(modinfo -F firmware "$driver" 2> /dev/null)
    done
    result=ok
    if [[ -z "$drivers" ]]; then result=NONE; elif [[ -z "$usable" ]]; then result=off; fi
    echo "DRIVER $result | $kind | $name | ${drivers:--} | firmware $there of $listed"
done < "$here/drivers.txt"
echo "DRIVER kernel $(uname -r)"
rpm -qa | grep -iE 'firmware|broadcom|kmod-|fwupd|^mesa-dri|sof' | sort | sed 's/^/DRIVER package /'
du -sh /usr/lib/firmware /usr/lib/modules | sed 's/^/DRIVER size /'
cat /etc/modprobe.d/*broadcom* /usr/lib/modprobe.d/*broadcom* 2> /dev/null | sed 's/^/DRIVER setting /'
find /usr/lib/firmware/mediatek -name '*7902*' -o -name '*7927*' -o -name '*6639*' | sed 's/^/DRIVER file /'
# Printing and scanning: the parts that find and use a printer without a driver, then the older drivers.
for package in cups cups-filters cups-browsed avahi nss-mdns ipp-usb sane-airscan plasma-print-manager plasma-print-manager-libs system-config-printer \
    hplip hplip-common gutenprint-cups splix foomatic-db printer-driver-brlaser epson-inkjet-printer-escpr cups-printerapp skanpage; do
    echo "PRINT $(rpm -q "$package" 2>&1 | head -n 1)"
done
for unit in cups.service cups.socket cups-browsed.service avahi-daemon.service avahi-daemon.socket ipp-usb.service; do
    echo "PRINT $unit $(systemctl is-enabled "$unit" 2>&1 | tail -n 1) $(systemctl is-active "$unit" 2>&1 | tail -n 1)"
done
grep '^hosts:' /etc/nsswitch.conf | sed 's/^/PRINT /'
lpinfo -m 2> /dev/null > /tmp/models
echo "PRINT models: $(wc -l < /tmp/models) in all"
for maker in HP Brother Canon Epson Samsung Lexmark Xerox Kyocera Ricoh; do
    echo "PRINT models: $maker $(grep -ci "$maker" /tmp/models)"
done
timeout 20 avahi-browse -at 2>&1 | head -n 5 | sed 's/^/PRINT browse /'
