%global tl_name udiss
%global tl_revision 75301

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1
Release:	%{tl_revision}.1
Summary:	A LaTeX bundle for typesetting dissertations
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/unicodetex/latex/udiss
License:	gpl3+ fdl
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/udiss.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/udiss.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/udiss.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The udiss bundle is a LaTeX-class-file developed to assist students in
typesetting their university dissertations. It is a collection of
multiple support files. Universities often have strict requirements
regarding the formatting of the dissertations/theses submitted to them.
This bundle pre-supplies a generic style (university-agnostic) for
creating dissertations. It also supports custom layouts required for
different universities.

