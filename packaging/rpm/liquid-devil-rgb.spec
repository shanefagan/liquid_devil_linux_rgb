Name:           liquid-devil-rgb
Version:        1.5.1
Release:        1%{?dist}
Summary:        Linux I2C RGB Lighting Control for PowerColor Radeon RX 7900 XTX Liquid Devil

License:        MIT
URL:            https://github.com/shanefagan/liquid_devil_linux_rgb
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python3-devel
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3-hatchling
BuildRequires:  python3-hatch-vcs
BuildRequires:  systemd-rpm-macros
Requires:       python3
Requires:       python3dist(click)
Requires:       i2c-tools

%description
Reverse-engineered hardware protocol implementation for the PowerColor Radeon RX
7900 XTX Liquid Devil V2 I2C RGB microcontroller (0x22). Includes OpenRGB SDK
sync client for real-time PC lighting mirroring at 30 FPS.

%prep
%autosetup -n liquid_devil_linux_rgb-%{version}

%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files liquid_devil_rgb
install -Dpm0644 systemd/liquid-devil-sync.service %{buildroot}%{_unitdir}/liquid-devil-sync.service

%files -f %{pyproject_files}
%license LICENSE
%doc README.md PROTOCOL.md
%{_bindir}/liquid-devil-rgb
%{_unitdir}/liquid-devil-sync.service

%changelog
* Sun Dec 20 2026 Shane Fagan <shane@performativenonsense.com> - 1.5.1-1
- Security: default OpenRGB SDK server binding to 127.0.0.1 instead of 0.0.0.0 (#4)
- Bump click to 8.5.1 (#5, #6)
- Make smbus2 optional extra [smbus], require Python >=3.11, remove broken rust-clippy workflow, and harmonise packaging/docs/CI (#7, #8)
- Align all fallback versions to 1.5.1

* Sun Dec 20 2026 Shane Fagan <shane@performativenonsense.com> - 1.5.0-1
- Sync spec version with v1.5.0 and migrate from deprecated %py3_build to %pyproject_* macros
- Install liquid-devil-sync.service into %{_unitdir}

* Thu Aug 06 2026 Shane Fagan <shane@performativenonsense.com> - 1.0.0-1
- Initial RPM release
