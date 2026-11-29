# TODO: review configure options:
# - FTL_JIT on !x86_64?
# - WEB_RTC (disabled by default in wpe port; BR: gstreamer-plugins-bad-devel (webrtc component) >= 1.20, openssl-devel)
# - WEB_RTC+MEDIA_STREAM (BR: openwebrtc)
# - ENABLE_ENCRYPTED_MEDIA, ENABLE_THUNDER (experimental; https://github.com/rdkcentral/Thunder)?
# - ENABLE_WPE_QT_API? (developer mode; BR: Qt6Quick Qt6Test)
# - WEBDRIVER_BIDI (experimental)
# - ENABLE_WEBXR (experimental; BR: OpenXR >= 1.0.20)
# - WK_WEB_EXTENSIONS (experimental)
# - USE_VULKAN (experimental; BR: vulkan-volk)
#
# Conditional build:
%bcond_without	api_1_1		# libWPEWebKit-1.1 (libsoup3 based) variant
%bcond_without	api_2_0		# libWPEWebKit-2.0 (libsoup3 based) variant
%bcond_with	lowmem		# try to reduce build memory usage by adjusting gcc gc
#
# it's not possible to build this with debuginfo on 32bit archs due to
# memory constraints during linking and x86_64 debuginfo packages kill poldek
%define		_enable_debug_packages		0
Summary:	Port of WebKit embeddable web component to WPE with HTTP/2 support
Summary(pl.UTF-8):	Port osadzalnego komponentu WWW WebKit do WPE z obsługą HTTP/2
Name:		wpe-webkit1.1
# NOTE: 2.54.x is stable, 2.55.x devel
Version:	2.54.3
Release:	1
License:	BSD-like
Group:		X11/Libraries
Source0:	https://wpewebkit.org/releases/wpewebkit-%{version}.tar.xz
# Source0-md5:	1ec13cd500cc6ae6ce60cbee4ef2ca4a
Patch0:		wpe-webkit-x32.patch
Patch1:		wpewebkit-32bit.patch
Patch2:		wpe-webkit-driver-version-suffix.patch
Patch3:		parallel-gir.patch
URL:		https://wpewebkit.org/
BuildRequires:	/usr/bin/ld.gold
BuildRequires:	EGL-devel
BuildRequires:	Mesa-libgbm-devel
BuildRequires:	OpenGLESv2-devel
BuildRequires:	at-spi2-atk-devel >= 2.5.3
BuildRequires:	atk-devel >= 1:2.16.0
BuildRequires:	bubblewrap >= 0.3.1
BuildRequires:	cairo-devel >= 1.16.0
BuildRequires:	cmake >= 3.20
BuildRequires:	docbook-dtd412-xml
BuildRequires:	enchant2-devel >= 2
# or libspiel-devel with -DUSE_SPIEL=ON
BuildRequires:	flite-devel >= 2.2
BuildRequires:	fontconfig-devel >= 2.13.0
BuildRequires:	freetype-devel >= 1:2.10.2
BuildRequires:	gettext-tools
BuildRequires:	gi-docgen
BuildRequires:	glib2-devel >= 1:2.70.0
BuildRequires:	glibc-misc
BuildRequires:	gobject-introspection-devel
BuildRequires:	gperf >= 3.0.1
# gstreamer,gstreamer-base
BuildRequires:	gstreamer-devel >= 1.18.4
BuildRequires:	gstreamer-gl-devel >= 1.18.4
# codecparsers,mpegts,webrtc
BuildRequires:	gstreamer-plugins-bad-devel >= 1.18.4
# allocators,app,audio,fft,pbutils,rtp,sdp,tag,video
BuildRequires:	gstreamer-plugins-base-devel >= 1.18.4
BuildRequires:	gstreamer-transcoder-devel >= 1.20
BuildRequires:	harfbuzz-devel >= 2.7.4
BuildRequires:	harfbuzz-icu-devel >= 2.7.4
BuildRequires:	hyphen-devel
BuildRequires:	lcms2-devel >= 2
BuildRequires:	libavif-devel >= 0.9.0
BuildRequires:	libdrm-devel
BuildRequires:	libepoxy-devel >= 1.5.4
BuildRequires:	libgcrypt-devel >= 1.7.0
BuildRequires:	libicu-devel >= 70.1
%{?with_api_2_0:BuildRequires:	libinput-devel >= 1.19.0}
BuildRequires:	libjpeg-devel
BuildRequires:	libjxl-devel >= 0.7.0
%{?with_api_2_0:BuildRequires:	libmanette-devel >= 0.2.4}
BuildRequires:	libpng-devel
BuildRequires:	libseccomp-devel
BuildRequires:	libsoup3-devel >= 3.0
# -std=c++23; WebKitCommon.cmake says gcc 12.2.0 is minimum
BuildRequires:	libstdc++-devel >= 6:12.2
BuildRequires:	libtasn1-devel
BuildRequires:	libwebp-devel
# for legacy API
BuildRequires:	libwpe-devel >= 1.14.0
BuildRequires:	libxml2-devel >= 1:2.9.13
BuildRequires:	libxslt-devel >= 1.1.13
BuildRequires:	ninja
BuildRequires:	openjpeg2-devel >= 2.2.0
BuildRequires:	perl-base >= 1:5.10.0
BuildRequires:	pkgconfig
BuildRequires:	python >= 1:2.7.0
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpmbuild(macros) >= 2.029
BuildRequires:	ruby >= 1:2.5
BuildRequires:	ruby-modules >= 1:2.5
%if "%{ruby_version}" >= "3.0"
# ruby-getoptlong or ruby-bundled-gems
BuildRequires:	rubygem(getoptlong)
%endif
BuildRequires:	sqlite3-devel >= 3
BuildRequires:	systemd-devel
BuildRequires:	tar >= 1:1.22
BuildRequires:	udev-devel
BuildRequires:	unifdef
%if %{with api_2_0}
BuildRequires:	wayland-devel >= 1.20
BuildRequires:	wayland-protocols >= 1.24
%endif
BuildRequires:	wpebackend-fdo-devel >= 1.9.0
BuildRequires:	xdg-dbus-proxy
BuildRequires:	xorg-lib-libxkbcommon-devel >= 0.4.0
BuildRequires:	xz
BuildRequires:	zlib-devel
Requires:	at-spi2-atk-libs%{?_isa} >= 2.5.3
Requires:	atk%{?_isa} >= 1:2.16.0
Requires:	cairo%{?_isa} >= 1.16.0
Requires:	fontconfig-libs%{?_isa} >= 2.13.0
Requires:	freetype%{?_isa} >= 1:2.10.2
Requires:	glib2%{?_isa} >= 1:2.70.0
Requires:	gstreamer%{?_isa} >= 1.2.3
Requires:	gstreamer-plugins-base%{?_isa} >= 1.2.3
Requires:	harfbuzz%{?_isa} >= 2.7.4
Requires:	libepoxy%{?_isa} >= 1.5.4
Requires:	libgcrypt%{?_isa} >= 1.7.0
Requires:	libjxl%{?_isa} >= 0.7.0
Requires:	libsoup3%{?_isa} >= 3.0.0
Requires:	libwpe%{?_isa} >= 1.14.0
Requires:	libxml2%{?_isa} >= 1:2.9.13
Requires:	libxslt%{?_isa} >= 1.1.13
Requires:	openjpeg2%{?_isa} >= 2.2.0
Requires:	wpebackend-fdo%{?_isa} >= 1.9.0
%ifarch %{ix86}
# requires SSE2 fp math
Requires:	cpuinfo(sse2)
%endif
# Source/cmake/WebKitCommon.cmake /WTF_CPU_
ExclusiveArch:	%{ix86} %{x8664} x32 %{arm} aarch64 loongarch64 mips mips64 ppc ppc64 ppc64le riscv64
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
wpe-webkit1.1 is a port of the WebKit embeddable web component to WPE
with HTTP/2 (libsoup 3) support.

WPE (Webkit Port for Embedded) is the reference WebKit port for
embedded and low-consumption computer devices.

%description -l pl.UTF-8
wpe-webkit1.1 to port osadzalnego komponentu WWW WebKit do WPE z
obsługą HTTP/2 (libsoup 3).

WPE (Webkit Port for Embedded) to wzorcowy port biblioteki WebKit dla
urządzeń komputerowych wbudowanych oraz o niskim poborze energii.

%package devel
Summary:	Development files for WebKit for WPE
Summary(pl.UTF-8):	Pliki programistyczne komponentu WebKit dla WPE
Group:		X11/Development/Libraries
Requires:	%{name} = %{version}-%{release}
Requires:	glib2-devel%{?_isa} >= 1:2.70.0
Requires:	libsoup3-devel%{?_isa} >= 3.0.0
Requires:	libstdc++-devel%{?_isa} >= 6:11.2
Requires:	libwpe-devel%{?_isa} >= 1.14.0

%description devel
Development files for WebKit for WPE with HTTP/2 support.

%description devel -l pl.UTF-8
Pliki programistyczne komponentu WebKit dla WPE z obsługą HTTP/2.

%package apidocs
Summary:	API documentation for WebKit WPE port with HTTP/2 support
Summary(pl.UTF-8):	Dokumentacja API portu WebKitu do WPE z obsługą HTTP/2
Group:		Documentation
BuildArch:	noarch

%description apidocs
API documentation for WebKit WPE port with HTTP/2 support.

%description apidocs -l pl.UTF-8
Dokumentacja API portu WebKitu do WPE z obsługą HTTP/2.

%package -n wpe-webkit2
Summary:	Port of WebKit embeddable web component to WPE with HTTP/2 support
Summary(pl.UTF-8):	Port osadzalnego komponentu WWW WebKit do WPE z obsługą HTTP/2
Group:		X11/Libraries
Requires:	at-spi2-atk-libs%{?_isa} >= 2.5.3
Requires:	atk%{?_isa} >= 1:2.16.0
Requires:	cairo%{?_isa} >= 1.16.0
Requires:	fontconfig-libs%{?_isa} >= 2.13.0
Requires:	freetype%{?_isa} >= 1:2.10.2
Requires:	glib2%{?_isa} >= 1:2.70.0
Requires:	gstreamer%{?_isa} >= 1.2.3
Requires:	gstreamer-plugins-base%{?_isa} >= 1.2.3
Requires:	harfbuzz%{?_isa} >= 2.7.4
Requires:	libepoxy%{?_isa} >= 1.5.4
Requires:	libgcrypt%{?_isa} >= 1.7.0
Requires:	libinput%{?_isa} >= 1.19.0
Requires:	libjxl%{?_isa} >= 0.7.0
Requires:	libmanette%{?_isa} >= 0.2.4
Requires:	libsoup3%{?_isa} >= 3.0.0
Requires:	libwpe%{?_isa} >= 1.14.0
Requires:	libxml2%{?_isa} >= 1:2.9.13
Requires:	libxslt%{?_isa} >= 1.1.13
Requires:	openjpeg2%{?_isa} >= 2.2.0
Requires:	wayland%{?_isa} >= 1.20
Requires:	wpebackend-fdo%{?_isa} >= 1.9.0
%ifarch %{ix86}
# requires SSE2 fp math
Requires:	cpuinfo(sse2)
%endif

%description -n wpe-webkit2
wpe-webkit2 is a port of the WebKit embeddable web component to WPE
with HTTP/2 (libsoup 3) support.

WPE (Webkit Port for Embedded) is the reference WebKit port for
embedded and low-consumption computer devices.

%description -n wpe-webkit2 -l pl.UTF-8
wpe-webkit2 to port osadzalnego komponentu WWW WebKit do WPE z
obsługą HTTP/2 (libsoup 3).

WPE (Webkit Port for Embedded) to wzorcowy port biblioteki WebKit dla
urządzeń komputerowych wbudowanych oraz o niskim poborze energii.

%package -n wpe-webkit2-devel
Summary:	Development files for WebKit for WPE with HTTP/2 support
Summary(pl.UTF-8):	Pliki programistyczne komponentu WebKit dla WPE z obsługą HTTP/2
Group:		X11/Development/Libraries
Requires:	glib2-devel%{?_isa} >= 1:2.70.0
Requires:	libsoup3-devel%{?_isa} >= 3.0.0
Requires:	libstdc++-devel%{?_isa} >= 6:11.2
Requires:	libwpe-devel%{?_isa} >= 1.14.0
Requires:	wpe-webkit2%{?_isa} = %{version}-%{release}

%description -n wpe-webkit2-devel
Development files for WebKit for WPE with HTTP/2 support.

%description -n wpe-webkit2-devel -l pl.UTF-8
Pliki programistyczne komponentu WebKit dla WPE z obsługą HTTP/2.

%package -n wpe-webkit2-apidocs
Summary:	API documentation for WebKit WPE port with HTTP/2 support
Summary(pl.UTF-8):	Dokumentacja API portu WebKitu do WPE z obsługą HTTP/2
Group:		Documentation
BuildArch:	noarch

%description -n wpe-webkit2-apidocs
API documentation for WebKit WPE port with HTTP/2 support.

%description -n wpe-webkit2-apidocs -l pl.UTF-8
Dokumentacja API portu WebKitu do WPE z obsługą HTTP/2.

%prep
%setup -q -n wpewebkit-%{version}
%patch -P0 -p1
%patch -P1 -p1
%patch -P2 -p1
%patch -P3 -p1

%build
CXXFLAGS="%{rpmcxxflags} -DNDEBUG %{?with_lowmem:--param ggc-min-expand=20 --param ggc-min-heapsize=65536}"
for kind in %{?with_api_1_1:soup3-1.1} %{?with_api_2_0:soup3-2.0} ; do
# USE_SYSTEM_MALLOC=ON (default in 32-bit builds) is broken as of v2.52.4 (bmalloc_CopyHeaders referred unconditionally in Source/JavaScriptCore/CMakeLists.txt)
%cmake -B build-${kind} -GNinja \
	-DENABLE_GEOLOCATION=ON \
	-DENABLE_GTKDOC=ON \
	-DENABLE_VIDEO=ON \
	-DENABLE_WEB_AUDIO=ON \
	-DENABLE_WEBGL=ON \
	$([ "$kind" = "soup3-1.1" ] && echo -DENABLE_WPE_1_1_API=ON -DENABLE_WPE_PLATFORM=OFF) \
%ifarch x32
	-DENABLE_C_LOOP=ON \
	-DENABLE_JIT=OFF \
	-DENABLE_SAMPLING_PROFILER=OFF \
%endif
	-DPORT=WPE \
	-DSHOULD_INSTALL_JS_SHELL=ON \
	-DUSE_LIBBACKTRACE=OFF \
%ifarch %{x8664} aarch64 loongarch64 mips64 ppc64 ppc64le riscv64
	-DUSE_SYSTEM_MALLOC=OFF \
%else
	-DUSE_SYSTEM_MALLOC=ON \
%endif
	%{?max_bundle_size:-DWEBKIT_MAX_BUNDLE_SIZE=%{max_bundle_size}}

%ninja_build -C build-${kind}
done

%install
rm -rf $RPM_BUILD_ROOT

for kind in %{?with_api_1_1:soup3-1.1} %{?with_api_2_0:soup3-2.0} ; do
%ninja_install -C build-${kind}
done

install -d $RPM_BUILD_ROOT%{_gidocdir}
%{__mv} $RPM_BUILD_ROOT%{_docdir}/wpe-* $RPM_BUILD_ROOT%{_gidocdir}

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%post	-n wpe-webkit2 -p /sbin/ldconfig
%postun	-n wpe-webkit2 -p /sbin/ldconfig

%if %{with api_1_1}
%files
%defattr(644,root,root,755)
%doc NEWS
%attr(755,root,root) %{_bindir}/WPEWebDriver-1.1
%{_libdir}/libWPEWebKit-1.1.so.*.*.*
%ghost %{_libdir}/libWPEWebKit-1.1.so.0
%{_libdir}/girepository-1.0/WPEJavaScriptCore-1.1.typelib
%{_libdir}/girepository-1.0/WPEWebExtension-1.1.typelib
%{_libdir}/girepository-1.0/WPEWebKit-1.1.typelib
%if "%{_libexecdir}" != "%{_libdir}"
%dir %{_libexecdir}/wpe-webkit-1.1
%endif
%attr(755,root,root) %{_libexecdir}/wpe-webkit-1.1/WPEGPUProcess
%attr(755,root,root) %{_libexecdir}/wpe-webkit-1.1/WPENetworkProcess
%attr(755,root,root) %{_libexecdir}/wpe-webkit-1.1/WPEWebProcess
%attr(755,root,root) %{_libexecdir}/wpe-webkit-1.1/jsc
%dir %{_libdir}/wpe-webkit-1.1
%dir %{_libdir}/wpe-webkit-1.1/injected-bundle
%{_libdir}/wpe-webkit-1.1/injected-bundle/libWPEInjectedBundle.so
%{_datadir}/wpe-webkit-1.1

%files devel
%defattr(644,root,root,755)
%{_libdir}/libWPEWebKit-1.1.so
%{_includedir}/wpe-webkit-1.1
%{_datadir}/gir-1.0/WPEJavaScriptCore-1.1.gir
%{_datadir}/gir-1.0/WPEWebExtension-1.1.gir
%{_datadir}/gir-1.0/WPEWebKit-1.1.gir
%{_pkgconfigdir}/wpe-web-extension-1.1.pc
%{_pkgconfigdir}/wpe-webkit-1.1.pc

%files apidocs
%defattr(644,root,root,755)
%{_gidocdir}/wpe-javascriptcore-1.1
%{_gidocdir}/wpe-web-extension-1.1
%{_gidocdir}/wpe-webkit-1.1
%endif

%if %{with api_2_0}
%files -n wpe-webkit2
%defattr(644,root,root,755)
%doc NEWS
%attr(755,root,root) %{_bindir}/WPEWebDriver-2.0
%{_libdir}/libWPEWebKit-2.0.so.*.*.*
%ghost %{_libdir}/libWPEWebKit-2.0.so.1
%{_libdir}/girepository-1.0/WPEJavaScriptCore-2.0.typelib
%{_libdir}/girepository-1.0/WPEPlatform-2.0.typelib
%{_libdir}/girepository-1.0/WPEPlatformDRM-2.0.typelib
%{_libdir}/girepository-1.0/WPEPlatformHeadless-2.0.typelib
%{_libdir}/girepository-1.0/WPEPlatformWayland-2.0.typelib
%{_libdir}/girepository-1.0/WPEWebKit-2.0.typelib
%{_libdir}/girepository-1.0/WPEWebProcessExtension-2.0.typelib
%if "%{_libexecdir}" != "%{_libdir}"
%dir %{_libexecdir}/wpe-webkit-2.0
%endif
%attr(755,root,root) %{_libexecdir}/wpe-webkit-2.0/WPEGPUProcess
%attr(755,root,root) %{_libexecdir}/wpe-webkit-2.0/WPENetworkProcess
%attr(755,root,root) %{_libexecdir}/wpe-webkit-2.0/WPEWebProcess
%attr(755,root,root) %{_libexecdir}/wpe-webkit-2.0/jsc
%dir %{_libdir}/wpe-webkit-2.0
%dir %{_libdir}/wpe-webkit-2.0/injected-bundle
%{_libdir}/wpe-webkit-2.0/injected-bundle/libWPEInjectedBundle.so
%{_datadir}/wpe-webkit-2.0

%files -n wpe-webkit2-devel
%defattr(644,root,root,755)
%{_libdir}/libWPEWebKit-2.0.so
%{_includedir}/wpe-webkit-2.0
%{_datadir}/gir-1.0/WPEJavaScriptCore-2.0.gir
%{_datadir}/gir-1.0/WPEPlatform-2.0.gir
%{_datadir}/gir-1.0/WPEPlatformDRM-2.0.gir
%{_datadir}/gir-1.0/WPEPlatformHeadless-2.0.gir
%{_datadir}/gir-1.0/WPEPlatformWayland-2.0.gir
%{_datadir}/gir-1.0/WPEWebKit-2.0.gir
%{_datadir}/gir-1.0/WPEWebProcessExtension-2.0.gir
%{_pkgconfigdir}/wpe-platform-2.0.pc
%{_pkgconfigdir}/wpe-platform-drm-2.0.pc
%{_pkgconfigdir}/wpe-platform-headless-2.0.pc
%{_pkgconfigdir}/wpe-platform-wayland-2.0.pc
%{_pkgconfigdir}/wpe-web-process-extension-2.0.pc
%{_pkgconfigdir}/wpe-webkit-2.0.pc

%files -n wpe-webkit2-apidocs
%defattr(644,root,root,755)
%{_gidocdir}/wpe-javascriptcore-2.0
%{_gidocdir}/wpe-platform-2.0
%{_gidocdir}/wpe-platform-drm-2.0
%{_gidocdir}/wpe-platform-headless-2.0
%{_gidocdir}/wpe-platform-wayland-2.0
%{_gidocdir}/wpe-web-process-extension-2.0
%{_gidocdir}/wpe-webkit-2.0
%endif
