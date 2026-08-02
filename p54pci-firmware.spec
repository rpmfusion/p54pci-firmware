Name:           p54pci-firmware
Version:        2.17.2.0
Release:        12%{?dist}
Summary:        Firmware for the Linux p54pci driver

License:        Redistributable, no modification permitted
URL:            https://wireless.wiki.kernel.org/en/users/drivers/p54
Source0:        http://daemonizer.de/prism54/prism54-fw/fw-softmac/%{version}.arm

BuildArch:      noarch

%description
Firmware for the Linux Kernel p54pci driver.

%prep
# Nothing to prep


%build
# Nothing to build


%install
mkdir -p %{buildroot}/lib/firmware
install -pm 0644 %{SOURCE0} %{buildroot}/lib/firmware/isl3886pci



%files
/lib/firmware/isl3886pci


%changelog
* Sun Aug 02 2026 RPM Fusion Release Engineering <leigh123linux@rpmfusion.org> - 2.17.2.0-12
- Rebuilt for https://fedoraproject.org/wiki/Fedora_45_Mass_Rebuild

* Mon Feb 02 2026 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 2.17.2.0-11
- Rebuilt for https://fedoraproject.org/wiki/Fedora_44_Mass_Rebuild

* Sun Jul 27 2025 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 2.17.2.0-10
- Rebuilt for https://fedoraproject.org/wiki/Fedora_43_Mass_Rebuild

* Wed Jan 29 2025 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 2.17.2.0-9
- Rebuilt for https://fedoraproject.org/wiki/Fedora_42_Mass_Rebuild

* Sat Aug 03 2024 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 2.17.2.0-8
- Rebuilt for https://fedoraproject.org/wiki/Fedora_41_Mass_Rebuild

* Sun Feb 04 2024 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 2.17.2.0-7
- Rebuilt for https://fedoraproject.org/wiki/Fedora_40_Mass_Rebuild

* Thu Aug 03 2023 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 2.17.2.0-6
- Rebuilt for https://fedoraproject.org/wiki/Fedora_39_Mass_Rebuild

* Mon Aug 08 2022 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 2.17.2.0-5
- Rebuilt for https://fedoraproject.org/wiki/Fedora_37_Mass_Rebuild and ffmpeg
  5.1

* Thu Feb 10 2022 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 2.17.2.0-4
- Rebuilt for https://fedoraproject.org/wiki/Fedora_36_Mass_Rebuild

* Wed Aug 04 2021 RPM Fusion Release Engineering <leigh123linux@gmail.com> - 2.17.2.0-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_35_Mass_Rebuild

* Thu Feb 04 2021 RPM Fusion Release Engineering <leigh123linux@gmail.com> - 2.17.2.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_34_Mass_Rebuild

* Wed Jan 20 2021 Nicolas Chauvet <kwizart@gmail.com> - 2.17.2.0-1
- Update to 2.17.2.0

* Fri Sep 04 2020 Nicolas Chauvet <kwizart@gmail.com> - 2.13.25.0-1
- Update to 2.13.25.0

* Fri Jul 11 2008 kwizart < kwizart at gmail.com > - 2.7.0.0-1
- Initial Fedora Package.

