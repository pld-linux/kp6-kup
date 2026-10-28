#
# Conditional build:
%bcond_with	tests		# build with tests
%define		kdeplasmaver	6.8.2
%define		qtver		6.10.0
%define		kfver		6.31.0
%define		kpname		kup

Summary:	Software for backup
Summary(pl.UTF-8):	Program do backupu
Name:		kp6-%{kpname}
Version:	6.8.2
Release:	1
License:	GPL v2+
Group:		X11/Applications
Source0:	https://download.kde.org/stable/plasma/%{kdeplasmaver}/%{kpname}-%{version}.tar.xz
# Source0-md5:	78e64161dbc754eac29a76f88370add5
URL:		http://www.kde.org/
BuildRequires:	Qt6Core-devel >= %{qtver}
BuildRequires:	gettext-tools
BuildRequires:	kf6-extra-cmake-modules >= %{kfver}
BuildRequires:	kf6-kcmutils-devel >= %{kfver}
BuildRequires:	kf6-kcrash-devel >= %{kfver}
BuildRequires:	kf6-kdbusaddons-devel >= %{kfver}
BuildRequires:	kf6-ki18n-devel >= %{kfver}
BuildRequires:	kf6-kidletime-devel >= %{kfver}
BuildRequires:	kf6-kio-devel >= %{kfver}
BuildRequires:	kf6-kjobwidgets-devel >= %{kfver}
BuildRequires:	kf6-knotifications-devel >= %{kfver}
BuildRequires:	kf6-kwidgetsaddons-devel >= %{kfver}
BuildRequires:	kf6-kxmlgui-devel >= %{kfver}
BuildRequires:	kf6-solid-devel >= %{kfver}
BuildRequires:	kp6-libplasma-devel >= %{kdeplasmaver}
BuildRequires:	libgit2-devel
BuildRequires:	ninja
BuildRequires:	qt6-build >= 5.6.0
BuildRequires:	shared-mime-info
Requires(post,postun):	desktop-file-utils
%requires_eq_to Qt6Core Qt6Core-devel
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Kup is created for helping people to keep up-to-date backups of their
personal files. Connecting a USB hard drive is the primary supported
way to store files, but saving files to a server over a network
connection is also possible for advanced users.

%description -l pl.UTF-8
Kup został stworzony, aby pomagać ludziom w utrzymywanie aktualnych
kopii zapasowych ich plików osobistych. Podłączenie dysku twardego USB
jest głównym obsługiwanym rozwiązaniem na przechowywanie
plików, ale zapisywanie plików na serwerze przez sieć jest
również możliwe dla zaawansowanych użytkowników.

%prep
%setup -q -n %{kpname}-%{version}

%build
%cmake -B build \
	-G Ninja \
	%{!?with_tests:-DBUILD_TESTING=OFF} \
	-DKDE_INSTALL_DOCBUNDLEDIR=%{_kdedocdir} \
	-DKDE_INSTALL_USE_QT_SYS_PATHS=ON
%ninja_build -C build

%if %{with tests}
ctest --test-dir build
%endif


%install
rm -rf $RPM_BUILD_ROOT
%ninja_install -C build

%find_lang %{kpname} --all-name --with-kde

%clean
rm -rf $RPM_BUILD_ROOT

%post
%update_desktop_database_post

%postun
%update_desktop_database_postun

%files -f %{kpname}.lang
%defattr(644,root,root,755)
%doc README.md
/etc/xdg/autostart/kup-daemon.desktop
%attr(755,root,root) %{_bindir}/kup-daemon
%attr(755,root,root) %{_bindir}/kup-filedigger
%attr(755,root,root) %{_bindir}/kup-purger
%{_libdir}/qt6/plugins/kf6/kfileitemaction/kupfileitemaction.so
%{_libdir}/qt6/plugins/kf6/kio/kio_bup.so
%{_libdir}/qt6/plugins/plasma/applets/org.kde.kupapplet.so
%{_libdir}/qt6/plugins/plasma/kcms/systemsettings_qwidgets/kcm_kup.so
%{_desktopdir}/kcm_kup.desktop
%{_desktopdir}/kup-daemon.desktop
%{_iconsdir}/hicolor/scalable/apps/kup.svg
%{_datadir}/knotifications6/kupdaemon.notifyrc
%{_datadir}/metainfo/org.kde.kup.appdata.xml
%{_datadir}/qlogging-categories6/kup.categories
