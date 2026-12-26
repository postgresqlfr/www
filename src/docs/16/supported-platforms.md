<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>17.6. Plateformes supportées</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="install-post.html" title="17.5. Initialisation post-installation" /><link rel="next" href="installation-platform-notes.html" title="17.7. Notes spécifiques à des plateformes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="installation.html">Procédure d'installation depuis le code source</a></span> » <span class="breadcrumb-node">Plateformes supportées</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="install-post.html" title="17.5. Initialisation post-installation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="installation-platform-notes.html" title="17.7. Notes spécifiques à des plateformes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">17.5. Initialisation post-installation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 17.7. Notes spécifiques à des plateformes</td></tr></table></div><div class="sect1" id="SUPPORTED-PLATFORMS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">17.6. Plateformes supportées <a href="#SUPPORTED-PLATFORMS" class="id_link">#</a></h2></div></div></div><p>
   Une plateforme (c'est-à-dire une combinaison d'un processeur et d'un système
   d'exploitation) est considérée comme supportée par la communauté des développeurs de
   <span class="productname">PostgreSQL</span> si le code permet le fonctionnement
   sur cette plateforme, et que la compilation et les tests de régression
   ont été récemment validés sur cette plateforme. Actuellement, la plupart
   des tests de compatibilité de plateforme se font automatiquement par des
   machines de tests dans la <a class="ulink" href="https://buildfarm.postgresql.org/" target="_top">ferme de compilation de
   PostgreSQL</a>. Si vous êtes intéressé par l'utilisation de
   <span class="productname">PostgreSQL</span> sur une plateforme qui n'est pas
   représentée dans la ferme de compilation, mais pour laquelle le code
   fonctionne ou peut fonctionner, nous vous suggérons fortement de monter
   une machine qui sera membre de la ferme pour que la compatibilité puisse
   être assurée dans la durée.
  </p><p>
   En général, <span class="productname">PostgreSQL</span> doit fonctionner sur
   les architectures processeur suivantes : x86, PowerPC, S/390, SPARC,
   ARM, MIPS, RISC-V et PA-RISC, incluant les variantes
   big-endian, little-endian, 32 bits et 64 bits si disponible. Il est
   souvent possible de compiler <span class="productname">PostgreSQL</span> sur
   un type de processeur non supporté en précisant
   <code class="option">--disable-spinlocks</code> ; mais les performances
   seront mauvaises.
  </p><p>
   De manière générale, <span class="productname">PostgreSQL</span> doit fonctionner
   sur les versions actuelles des systèmes d'exploitation suivants : Linux,
   Windows, FreeBSD, OpenBSD, NetBSD, DragonFlyBSD, macOS, AIX, Solaris et
   illumos. D'autres systèmes de type
   Unix peuvent aussi fonctionner, mais ne sont pas testés pour le moment. Dans
   la plupart des cas, toutes les architectures processeurs supportées par
   un système d'exploitation donné fonctionneront. Cherchez dans le
   répertoire <a class="xref" href="installation-platform-notes.html" title="17.7. Notes spécifiques à des plateformes">Section 17.7</a> ci-dessous pour
   voir s'il y a des informations spécifiques à votre système d'exploitation,
   tout particulièrement dans le cas d'un ancien système.
  </p><p>
   Si vous avez des problèmes d'installation sur une plateforme connue
   comme supportée d'après des résultats récents de la ferme de
   compilation, merci de rapporter cette information à
   <code class="email">&lt;<a class="email" href="mailto:pgsql-bugs@lists.postgresql.org">pgsql-bugs@lists.postgresql.org</a>&gt;</code>. Si vous êtes intéressé pour porter
   <span class="productname">PostgreSQL</span> sur une nouvelle plateforme,
   <code class="email">&lt;<a class="email" href="mailto:pgsql-hackers@lists.postgresql.org">pgsql-hackers@lists.postgresql.org</a>&gt;</code> est l'endroit approprié pour en
   discuter.
  </p><p>
   Les versions historiques de <span class="productname">PostgreSQL</span> ou POSTGRES
   tournent aussi sur les architectures CPU telles que Alpha, Itanium, M32R, M68K,
   M88K, NS32K, SuperH, et VAX, et les systèmes d'exploitation tels que 4.3BSD, BEOS,
   BSD/OS, DG/UX, Dynix, HP-UX, IRIX, NeXTSTEP, QNX, SCO, SINIX, Sprite, SunOS,
   Tru64 UNIX, et ULTRIX.
  </p></div></div></body></html>