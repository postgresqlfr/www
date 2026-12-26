<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>75.3. Format des fichiers BKI</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="system-catalog-initial-data.html" title="75.2. Données initiales du catalogue système" /><link rel="next" href="bki-commands.html" title="75.4. Commandes BKI" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="bki.html">Déclaration du catalogue système et contenu initial</a></span> » <span class="breadcrumb-node">Format des fichiers <acronym class="acronym">BKI</acronym></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="system-catalog-initial-data.html" title="75.2. Données initiales du catalogue système">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="bki.html" title="Chapitre 75. Déclaration du catalogue système et contenu initial">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="bki-commands.html" title="75.4. Commandes BKI">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">75.2. Données initiales du catalogue système </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 75.4. Commandes <acronym class="acronym">BKI</acronym></td></tr></table></div><div class="sect1" id="BKI-FORMAT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">75.3. Format des fichiers <acronym class="acronym">BKI</acronym> <a href="#BKI-FORMAT" class="id_link">#</a></h2></div></div></div><p>
   Cette section décrit l'interprétation des fichiers <acronym class="acronym">BKI</acronym>
   par le moteur de <span class="productname">PostgreSQL</span>. Cette description
   est plus facile à comprendre si le fichier <code class="filename">postgres.bki</code>
   est utilisé comme exemple.
  </p><p>
   L'entrée de <acronym class="acronym">BKI</acronym> représente une séquence de commandes. Les
   commandes sont constituées de lexèmes
   (<span class="foreignphrase"><em class="foreignphrase">tokens</em></span>) dont le nombre dépend de la syntaxe de
   la commande. Les lexèmes sont habituellement séparés par des espaces
   fines, mais en l'absence d'ambiguïté ce n'est pas nécessaire. Il n'y a pas
   de séparateur spécial pour les commandes ; le prochain lexème qui ne
   peut syntaxiquement pas appartenir à la commande qui précède en lance une
   autre. (En général, il est préférable, pour des raisons de clarté, de
   placer toute nouvelle commande sur une nouvelle ligne.) Les lexèmes peuvent être
   des mots clés, des caractères spéciaux (parenthèses, virgules, etc.),
   identifiants, nombres ou
   chaînes de caractères entre guillemets simples. Tous sont sensibles à la
   casse.
  </p><p>
   Les lignes qui débutent par <code class="literal">#</code> sont ignorées.
  </p></div></div></body></html>