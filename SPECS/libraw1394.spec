%bcond_with     32bit
Name:           libraw1394
Version:        2.1.2
Release:        1%{?dist}
Summary:        Library providing low-level IEEE-1394 access
Summary(ru):    Библиотека низкоуровневого доступа к IEEE-1394

License:        LicenseRef-Callaway-LGPLv2+
URL:            http://www.dennedy.org/libraw1394/
Source0:        http://www.kernel.org/pub/linux/libs/ieee1394/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: libraw1394 не собирается на s390*.
# EN: libraw1394 does not build on s390*.
ExcludeArch:    s390 s390x

BuildRequires:  gcc
BuildRequires:  kernel-headers
BuildRequires:  make
BuildRequires:  pkgconfig

%description
The libraw1394 library provides direct access to the IEEE-1394 bus. Support for
both the obsolete ieee1394 interface and the new firewire interface are
included, with run-time detection of the active stack.

%description -l ru
Библиотека libraw1394 предоставляет прямой доступ к шине IEEE-1394. Поддерживаются
как устаревший интерфейс ieee1394, так и новый интерфейс firewire, с
определением активного стека во время выполнения.

%package        devel
Summary:        Development libs for libraw1394
Summary(ru):    Файлы для разработки libraw1394
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig

%description -n %{name}-devel
Development libraries needed to build applications against libraw1394.

%description -l ru -n %{name}-devel
Файлы разработки, необходимые для сборки приложений с использованием libraw1394.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64
%configure64 --disable-static
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif
find %{buildroot} -type f -name '*.la' -delete

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING.LIB
%doc README NEWS
%{_bindir}/dumpiso
%{_bindir}/sendiso
%{_bindir}/testlibraw
%{_libdir}/libraw1394.so.*
%{_mandir}/man1/dumpiso.1*
%{_mandir}/man1/sendiso.1*
%{_mandir}/man1/testlibraw.1*
%{_mandir}/man5/isodump.5*

%files devel
%doc doc/libraw1394.sgml
%{_includedir}/libraw1394/
%{_libdir}/libraw1394.so
%{_libdir}/pkgconfig/libraw1394.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 2.1.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
