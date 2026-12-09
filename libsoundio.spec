%define major 2
%define libname %mklibname soundio %{major}
%define devname %mklibname soundio -d

Summary:	C library for cross-platform real-time audio input and output
Name:	libsoundio
Version:	2.0.1
Release:	3
License:	MIT
Group:	Sound
Url:		http://libsound.io/
# Fork more active: https://github.com/Kiterai/libsoundio
Source0:	https://github.com/andrewrk/libsoundio/archive/%{version}/%{name}-%{version}-7.tar.gz
Patch0:	libsoundio-2.0.1-fix-narrowing-conversion-warnings.patch
Patch1:	libsoundio-2.0.7-fix-cmake-minimum-version.patch
BuildRequires:	cmake
BuildRequires:	doxygen
BuildRequires:	make
BuildRequires:	pkgconfig(alsa)
BuildRequires:	pkgconfig(jack)
BuildRequires:	pkgconfig(libpulse)
Requires:	%{libname} = %{EVRD}

%description
C library providing cross-platform audio input and output. The API is suitable
for real-time software such as digital audio workstations as well as consumer
software such as music players. This library is an abstraction; however in the
delicate balance between performance and power, and API convenience, the scale
is tipped closer to the former. Features that only exist in some sound
back-ends are exposed.

%files
%doc CHANGELOG.md LICENSE README.md
%{_bindir}/sio_*

#-----------------------------------------------------------------------------

%package -n %{libname}
Summary:	Library files for %{name}
Group:		System/Libraries

%description -n %{libname}
This package contains the library files for %{name}.

%files -n %{libname}
%doc LICENSE
%{_libdir}/%{name}.so.%{major}*

#-----------------------------------------------------------------------------

%package -n %{devname}
Summary:	Development files for %{name}
Group:		Development/C
Requires:	%{libname} = %{EVRD}
Provides:	soundio-devel = %{EVRD}

%description -n %{devname}
This package contains libraries and header files for developing applications
that use %{name}.

%files -n %{devname}
%doc CHANGELOG.md LICENSE
%doc build/html/*
%{_includedir}/soundio/*.h
%{_libdir}/%{name}.so
%{_datadir}/cmake/Modules/FindSoundIo.cmake

#-----------------------------------------------------------------------------

%prep
%autosetup -p1 -n %{name}-%{version}-7


%build
%cmake \
	-DBUILD_STATIC_LIBS="OFF" \
	-DBUILD_TESTS="OFF" \
	-DENABLE_COREAUDIO="OFF" \
	-DENABLE_WASAPI="OFF" \
	-DCMAKE_BUILD_TYPE=Release

%make_build

# Since this is a library, build the dev docs
%make doc


%install
%make_install -C build

# Install the cmake module for the library
mkdir -p %{buildroot}/%{_datadir}/cmake/Modules/
install -m 0644 doc/FindSoundIo.cmake %{buildroot}/%{_datadir}/cmake/Modules/
