%global tl_name datatool-english
%global tl_revision 74590

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1
Release:	%{tl_revision}.1
Summary:	English language support for datatool.sty v3.0+
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/datatool-english
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/datatool-english.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/datatool-english.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/datatool-english.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Requires:	texlive(datatool)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The datatool-english bundle provides English language support for the
datatool package (v3.0+). The *.ldf files should all be placed somewhere
on TeX's path. These files don't require any explicit loading. They will
automatically be input by datatool-base.sty (or relevant supplementary
package) if they are found and required by the tracklang localisation
settings. See the datatool v3.0+ and tracklang user manuals for further
details. The English files provide encoding support for UTF-8 and
ISO-8859-1 (Latin 1). Any other encoding will be treated as US-ASCII.
This bundle also includes limited support for Old English (Anglo-Saxon)
mainly to provide an example for a language that has multiple scripts
(in this case, Latin and Runic) or for a language that has an extended
Latin or non-Latin script. The language codes are ang-Latn for Anglo-
Saxon Latin Script and ang-Runr for Anglo-Saxon Runic Script. There's
only support for UTF-8 with the Anglo-Saxon files.

