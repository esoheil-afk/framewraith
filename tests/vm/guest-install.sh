#!/usr/bin/env bash
# Runs as root inside the live ISO during the automatic test. Installs without
# anyone clicking, using the same steps as the install window.
exec > /dev/ttyS0 2>&1
echo "TEST live-ready"
# What the TPM measured on the way here. The startup file must not be in it.
measured=/sys/kernel/security/tpm0/binary_bios_measurements
ls -l $measured
strings -n 5 $measured | grep -iE 'rmmod|initr|vmlinuz|linux ' | cut -c1-160 | tail -n 12
if strings -n 5 $measured | grep -qE '^(\(.*\))?/.*(initrd|initramfs)[^ ]*$|^Linux initrd'; then echo "TEST tpm-measured-startup-file"; fi
sleep 100   # time for the desktop and the first window to appear in pictures
# try.py sets this PC's clock 5 hours back, like a Windows PC in New York.
echo "TEST first-clock $(timedatectl show -p Timezone --value) $(date)"
journalctl -b -u switchkit-guess-zone.service --no-pager | tail -n 5
# shellcheck source=/dev/null
source /switchkit-payload/info
cat /switchkit-payload/info
progress=/usr/share/cockpit/anaconda-webui/switchkit-progress.json
echo "TEST drives $(cat /usr/share/cockpit/anaconda-webui/switchkit-drives.json)"

cat /usr/share/anaconda/interactive-defaults.ks - > /tmp/test.ks <<'KS'
lang en_US.UTF-8
keyboard --vckeymap=us
timezone America/New_York --utc
ignoredisk --only-use=nvme0n1
clearpart --all --initlabel --drives=nvme0n1
autopart
rootpw --lock
xconfig --startxonboot
user --name=tester --password=tester1 --plaintext --groups=wheel
KS
setenforce 0
mkdir -p /run/anaconda
start=$SECONDS
echo "TEST install-start"
# The live installer ignores prepared answers. Only here, let it read them.
startup="$(python3 -c 'import pyanaconda.startup_utils as m; print(m.__file__)')"
grep -q 'if options.ksfile and not options.liveinst:' "$startup"
sed -i 's/if options.ksfile and not options.liveinst:/if options.ksfile:/' "$startup"
# It also expects to be started from someone's desktop.
uid="$(id -u liveuser)"
export PKEXEC_UID="$uid" DBUS_SESSION_BUS_ADDRESS="unix:path=/run/user/$uid/bus"
anaconda --liveinst --cmdline --kickstart=/tmp/test.ks > /tmp/anaconda-console.log 2>&1 &
pid=$!
# Where the time goes: "wa" is waiting for a disk or the ISO, "us" and "sy" is the processor.
vmstat -t 30 60 | sed "s/^/VMSTAT /" &
meter=$!
while kill -0 $pid 2> /dev/null; do
    echo "TEST progress $((SECONDS - start))s $(tr -s ' ' < $progress)"
    sleep 10
done
wait $pid; status=$?
kill $meter 2> /dev/null
echo "TEST install-end status=$status seconds=$((SECONDS - start))"
if [[ $status != 0 ]]; then
    tail -n 60 /tmp/anaconda-console.log
    grep -iE "error|fail|traceback" -A15 /tmp/anaconda.log | tail -n 150
fi
tail -n 25 /tmp/anacoda_custom_logs/*.log
echo "TEST installer-window"
systemd-run --quiet --machine=liveuser@.host --user liveinst
sleep 75
echo "TEST clock $(timedatectl show -p Timezone --value) $(systemctl is-active switchkit-watch-installer.service)"
journalctl -b -u switchkit-watch-installer.service --no-pager | tail -n 15
# What people see between "Restart now" and the restart. Sets what that button sets.
echo "TEST restarting"
python3 - <<'PY'
from pyanaconda.modules.common.constants.services import RUNTIME
from pyanaconda.modules.common.structures.reboot import RebootData
data = RebootData()
data.action = 1
RUNTIME.get_proxy().Reboot = RebootData.to_structure(data)
PY
sleep 70
journalctl -b -u switchkit-watch-installer.service --no-pager | grep 'Restarting:'
echo "TEST done"
systemctl poweroff
