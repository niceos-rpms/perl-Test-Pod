Name:           perl-Test-Pod
Version:        1.52
Release:        1%{?dist}
Summary:        Test POD files for correctness
Summary(ru):    Проверка файлов POD на корректность
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Test-Pod
Source0:        https://cpan.metacpan.org/authors/id/E/ET/ETHER/Test-Pod-%{version}.tar.gz
BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(File::Find)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(Pod::Simple) >= 3.05
BuildRequires:  perl(strict)
BuildRequires:  perl(Test::Builder)
BuildRequires:  perl(Test::Builder::Tester) >= 1.02
BuildRequires:  perl(Test::More) >= 0.62
BuildRequires:  perl(warnings)

Requires:       perl(File::Find)
Requires:       perl(Pod::Simple) >= 3.05
Requires:       perl(Test::More) >= 0.62

%global         __requires_exclude %{?__requires_exclude:%{__requires_exclude}|}^perl\\(Pod::Simple\\)$
%global         __provides_exclude_from %{?__provides_exclude_from:%{__provides_exclude_from}|}^%{_libexecdir}

%description
Test::Pod provides helper functions for checking POD files for errors and warnings
as part of a test suite, using Pod::Simple for the underlying parsing.

%description -l ru
Модуль предоставляет вспомогательные средства для проверки файлов POD на ошибки и
предупреждения в составе тестов, используя Pod::Simple для основной логики.

%package        tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       perl-Test-Harness

%description -n %{name}-tests
Tests shipped with %{name}. You can run them with:
"%{_libexecdir}/%{name}/test".

%description -l ru -n %{name}-tests
Набор тестов из %{name}. Запуск возможен командой:
«%{_libexecdir}/%{name}/test».

%prep
%autosetup -n Test-Pod-%{version}

# RU: Помогаем генераторам распознать perl-скрипты и выставляем корректный shebang.
# EN: Help generators recognize Perl scripts and ensure a proper shebang.
for F in t/*.t; do
    %{__perl} -i -MConfig -ple \
        'print $Config{startperl} if $. == 1 && !s{\A#!.*perl\b}{$Config{startperl}}' "$F"
    chmod 0755 "$F"
done

%build
# RU: Сборка через ExtUtils::MakeMaker; отключаем packlist/perllocal для чистой установки.
# EN: Build via ExtUtils::MakeMaker; disable packlist/perllocal for a clean install.
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

# RU: Устанавливаем тесты в отдельный служебный каталог и добавляем запускающий скрипт.
# EN: Install tests into a separate helper directory and add a runner script.
install -d %{buildroot}%{_libexecdir}/%{name}
cp -a t   %{buildroot}%{_libexecdir}/%{name}/
cp -a lib %{buildroot}%{_libexecdir}/%{name}/

cat > %{buildroot}%{_libexecdir}/%{name}/test <<'EOF'
#!/bin/sh
cd %{_libexecdir}/%{name} && exec prove -I . -j "$(getconf _NPROCESSORS_ONLN)"
EOF
chmod 0755 %{buildroot}%{_libexecdir}/%{name}/test

%check
LC_ALL=C %{__make} test

%files -f %{name}.files
%doc Changes README

%files -n %{name}-tests
%{_libexecdir}/%{name}

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.52-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
