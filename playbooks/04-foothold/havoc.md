# Havoc

- [ ] Not on the OSCP exam: Havoc is kept out as a safe reading; OffSec names Empire and Covenant as allowed C2 frameworks but does not name Havoc
- [ ] Havoc's upstream repository is archived and gets no fixes; this pins its final main revision, c84f7755a8b1c0f737576bdd3a0e982a296012f1

## Build on Kali
Havoc is not a pwn-shop package. Clone and pin the reviewed source:
git clone https://github.com/HavocFramework/Havoc.git
cd Havoc
git checkout c84f7755a8b1c0f737576bdd3a0e982a296012f1
Install its documented Debian/Kali build dependencies:
sudo apt update
sudo apt install -y git build-essential apt-utils cmake libfontconfig1 libglu1-mesa-dev libgtest-dev libspdlog-dev libboost-all-dev libncurses5-dev libgdbm-dev libssl-dev libreadline-dev libffi-dev libsqlite3-dev libbz2-dev mesa-common-dev qtbase5-dev qtchooser qt5-qmake qtbase5-dev-tools libqt5websockets5 libqt5websockets5-dev qtdeclarative5-dev golang-go python3-dev mingw-w64 nasm
Fetch the teamserver's Go modules and build both binaries:
cd teamserver
go mod download golang.org/x/sys
go mod download github.com/ugorji/go
cd ..
make ts-build
make client-build
- [ ] Build both from the Havoc root; the result is one ./havoc executable with server and client subcommands
- [ ] Current reference: https://havocframework.com/docs/installation

## A single-operator profile
Keep the teamserver on localhost and replace the sample operators and passwords:
cat > profiles/operation.yaotl <<'EOF'
Teamserver {
    Host = "127.0.0.1"
    Port = 40056
}

Operators {
    user "<Username>" {
        Password = "<Password>"
    }
}

Demon {
    Sleep = 2
    Jitter = 15
    TrustXForwardedFor = false
}
EOF
- [ ] The teamserver finds x86_64-w64-mingw32-gcc, i686-w64-mingw32-gcc and nasm itself when no Build block is given
- [ ] Add a Teamserver Build block only to override those compiler paths
- [ ] Profile syntax and optional Listener, Service and Webhook blocks: https://havocframework.com/docs/profiles

## Start and connect
In the first terminal, from the Havoc root:
./havoc server --profile ./profiles/operation.yaotl -v --debug
In a second terminal:
./havoc client
- [ ] In the connection dialog choose a local profile name, Host 127.0.0.1, Port 40056, and the operator from operation.yaotl
- [ ] All teamserver interaction data is written below Havoc/data/; protect that folder and the credentials in the profile

## An HTTP or HTTPS listener
- [ ] View, Listeners, Add; choose HTTP or HTTPS
- [ ] Hosts contains <LHOST>; Host (Bind) is 0.0.0.0; Port and PortConn are <LPORT>; Host Rotation is round-robin
- [ ] Keep User Agent, Headers and Uris consistent with the profile; an agent cannot call back if its request headers do not match
- [ ] HTTPS without a Cert block makes a random certificate and key; to use my own, set both paths in the profile's Cert block
- [ ] The listener table and event viewer show bind errors and new connections

## Build and task a Demon
- [ ] Attack, Payload opens Demon generation; select the listener, Windows architecture and EXE, DLL or shellcode output
- [ ] Set Sleep and the injection options deliberately; the defaults are not an antivirus or EDR bypass
- [ ] Save the generated payload, transfer it to the authorized Windows target and run it
- [ ] Select the new session and use help for its command syntax; checkin requests fresh metadata
- [ ] Demon supports shell, powershell, upload, download, socks, rportfwd and pivot; each command's help is authoritative for its arguments
- [ ] Agent features and commands: https://havocframework.com/docs/agent

## Cleanup
In each Demon session after saving evidence:
exit
Remove its listener from View, Listeners, close the client, then stop the teamserver with Ctrl+C.
Delete the checkout, including operation.yaotl and Havoc/data/, only after exporting required evidence:
cd ..
rm -rf Havoc
- [ ] Remove target-side Demon files and any persistence separately; exit and listener removal do not delete them
