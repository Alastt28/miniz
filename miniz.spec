Name: miniz
Version: 3.1.2
Release: alt1

Summary: Single C source file compression library
License: MIT
Group: System/Libraries
Url: https://github.com/richgel999/miniz

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake
BuildRequires: gcc

%description
Miniz is a lossless, high performance data compression library in a single
source file that implements the zlib (RFC 1950) and Deflate (RFC 1951)
compressed data format specification standards.

%package -n libminiz3
Summary: Shared library for %name
Group: System/Libraries

%description -n libminiz3
This package contains the shared library for %name.

%package -n libminiz-devel
Summary: Development files for %name
Group: Development/C
Requires: libminiz3 = %EVR

%description -n libminiz-devel
This package contains header files and development libraries for %name.

%prep
%setup

%build
%cmake \
	-DBUILD_SHARED_LIBS=ON \
	-DBUILD_EXAMPLES=OFF \
	-DBUILD_TESTS=OFF
%cmake_build

%install
%cmake_install

%files -n libminiz3
%doc LICENSE readme.md ChangeLog.md
%_libdir/libminiz.so.3*

%files -n libminiz-devel
%_includedir/%name/
%_libdir/libminiz.so
%_libdir/pkgconfig/%name.pc
%_libdir/cmake/%name/

%changelog
* Thu Dec 31 2026 Alastt28 <alastt62@gmail.com> 3.1.2-alt1
- First build for Sisyphus