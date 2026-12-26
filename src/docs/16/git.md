<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>I.1. Récupérer les sources via Git</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sourcerepo.html" title="Annexe I. Dépôt du code source" /><link rel="next" href="docguide.html" title="Annexe J. Documentation" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="sourcerepo.html">Dépôt du code source</a></span> » <span class="breadcrumb-node">Récupérer les sources via <span class="productname">Git</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sourcerepo.html" title="Annexe I. Dépôt du code source">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sourcerepo.html" title="Annexe I. Dépôt du code source">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="docguide.html" title="Annexe J. Documentation">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Annexe I. Dépôt du code source </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Annexe J. Documentation</td></tr></table></div><div class="sect1" id="GIT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">I.1. Récupérer les sources via <span class="productname">Git</span> <a href="#GIT" class="id_link">#</a></h2></div></div></div><p>
   Avec <span class="productname">Git</span>, vous devez avoir une copie du dépôt de code sur
   votre machine locale, pour que vous ayez accès à tout l'historique et les
   branches sans avoir besoin d'être en ligne. C'est le moyen le plus rapide
   et le plus flexible pour développer ou tester des correctifs.
  </p><div class="procedure" id="id-1.11.10.5.3"><p class="title"><strong>Git</strong></p><ol class="procedure" type="1"><li class="step"><p>
     Vous aurez besoin d'une version installée de <span class="productname">Git</span>, que
     vous pouvez obtenir sur <a class="ulink" href="https://git-scm.com" target="_top">https://git-scm.com</a>. La
     plupart des systèmes ont actuellement une version récente de
     <span class="application">Git</span> installée par défaut ou disponible dans le système
     de paquets.
    </p></li><li class="step"><p>
     Pour commencer à utiliser le dépôt <span class="productname">Git</span>, commencez
     par faire un clone du miroir officiel :

     </p><pre class="programlisting">
git clone https://git.postgresql.org/git/postgresql.git
     </pre><p>

     Ceci va copier intégralement le dépôt sur votre machine locale, ce qui
     prendra un peu de temps, notamment si vous avez une connexion lente.
     Les fichiers seront placés dans un nouveau sous-répertoire de votre répertoire
     courant, qui sera nommé <code class="filename">postgresql</code>.
    </p></li><li class="step"><p>
     À chaque fois que vous voulez obtenir les dernières mises à jour, allez
     dans le dépôt avec la commande <code class="command">cd</code> et exécutez la commande qui
     suit :

     </p><pre class="programlisting">
git fetch
     </pre><p>
    </p></li></ol></div><p>
   <span class="productname">Git</span> peut faire bien plus de choses que de simplement
   récupérer les sources. Pour plus d'informations, consultez les pages de manuel de
   <span class="productname">Git</span> ou visitez le site <a class="ulink" href="https://git-scm.com" target="_top">https://git-scm.com</a>.
  </p></div></div></body></html>