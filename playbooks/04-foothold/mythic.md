# Mythic

- [ ] Not on the OSCP exam: Mythic is kept out as a safe reading; OffSec names Empire and Covenant as allowed C2 frameworks but does not name Mythic

## Install on Kali
Mythic is not a pwn-shop package. Docker with the compose plugin is a prerequisite; check it before cloning:
sudo docker version
sudo docker compose version
Use a VM with at least two CPUs and 4 GB of RAM, then:
git clone https://github.com/its-a-feature/Mythic --depth 1 --single-branch
cd Mythic
git checkout 94fc3df4dbfe78c7e8208099d157f48c9723b5d8
sudo make
- [ ] That revision is stable Mythic v3.4.0.62; run sudo make again after every later git pull so mythic-cli matches the server
- [ ] Use the mythic-cli binary in this Mythic folder, not another checkout's
- [ ] Docker installation is separate: follow Docker's current Debian instructions rather than an unrelated distribution's helper script

## Agents and the HTTP profile
Mythic starts with no agents or C2 profiles. Apollo is for Windows, Poseidon for Linux and macOS:
sudo ./mythic-cli install github https://github.com/MythicAgents/Apollo
sudo ./mythic-cli install github https://github.com/MythicAgents/poseidon
sudo ./mythic-cli install github https://github.com/MythicC2Profiles/http
sudo ./mythic-cli start
sudo ./mythic-cli status
- [ ] Repeat an install with -f to overwrite and update that service
- [ ] status must show the main services and installed services running; sudo ./mythic-cli logs mythic_server diagnoses the backend
- [ ] Current references: https://docs.mythic-c2.net/installation and https://docs.mythic-c2.net/quick-usage

## Log in
Open the Nginx UI on the Kali machine:
https://127.0.0.1:7443
The default user is mythic_admin; its initial random password is in .env:
sudo grep '^MYTHIC_ADMIN_PASSWORD=' .env
- [ ] Select an active operation in the top bar; callbacks and payloads belong to the current operation
- [ ] The UI port is 7443, not an agent's callback port; keep the other backend ports bound to localhost

## Build a payload
- [ ] Hazard icon, New Payload, or Create, Create Payload
- [ ] Pick the operating system, then Apollo for Windows or Poseidon for Linux/macOS; fill in its build parameters
- [ ] Select the commands to stamp into the agent, then Next
- [ ] Enable the HTTP profile; set Callback host to <LHOST> and Callback port to <LPORT>
- [ ] Name and describe the payload, Next, Submit, and wait for the green success notification
- [ ] Hazard icon, then the green download icon beside the payload; transfer and run it only on the authorized target
The HTTP profile listens on port 80 by default. For HTTPS or another port, open the headphones icon, Configure the http profile, set its port and use_ssl, then restart it there before building the callback.
- [ ] With use_ssl true the profile can generate a self-signed certificate, or use certificate and key files uploaded through Manage Files
- [ ] The profile starts automatically when a payload is built if it was not already running

## Callbacks and tasks
- [ ] Phone icon opens Active Callbacks; select the new callback's row
- [ ] Enter a command and its arguments in the bottom pane to create a task; read status and output in that callback
- [ ] Use the agent's own help and command list: available commands and arguments differ between Apollo and Poseidon
- [ ] Downloaded files and task output remain operation evidence; save what the report needs before cleanup
- [ ] HTTP profile details: https://docs.mythic-c2.net/operational-pieces/c2-profiles/http

## Stop and remove
Stop every Mythic container from the checkout:
sudo ./mythic-cli stop
To destroy the operation's containers, networks and Docker volumes as well:
sudo docker compose down --volumes --remove-orphans
cd ..
rm -rf Mythic
- [ ] The down command irreversibly deletes the database and stored files in those volumes; export evidence first
- [ ] Removing the checkout also removes its downloaded agent and profile source and the .env credentials
- [ ] Stop and remove target-side agents separately; shutting down Mythic does not uninstall them
