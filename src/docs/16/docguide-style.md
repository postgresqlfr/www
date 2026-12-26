<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>J.6. Guide des styles</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="docguide-authoring.html" title="J.5. Écriture de la documentation" /><link rel="next" href="limits.html" title="Annexe K. Limites PostgreSQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="docguide.html">Documentation</a></span> » <span class="breadcrumb-node">Guide des styles</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="docguide-authoring.html" title="J.5. Écriture de la documentation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="docguide.html" title="Annexe J. Documentation">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="limits.html" title="Annexe K. Limites PostgreSQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">J.5. Écriture de la documentation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Annexe K. Limites <span class="productname">PostgreSQL</span></td></tr></table></div><div class="sect1" id="DOCGUIDE-STYLE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">J.6. Guide des styles <a href="#DOCGUIDE-STYLE" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="docguide-style.html#DOCGUIDE-STYLE-REF-PAGES">J.6.1. Pages de références</a></span></dt></dl></div><div class="sect2" id="DOCGUIDE-STYLE-REF-PAGES"><div class="titlepage"><div><div><h3 class="title">J.6.1. Pages de références <a href="#DOCGUIDE-STYLE-REF-PAGES" class="id_link">#</a></h3></div></div></div><p>
       Les pages de références obéissent à des règles de standardisation.
       De cette façon, les utilisateurs retrouvent plus rapidement l'information
       souhaitée, et cela encourage également les rédacteurs à documenter tous
       les aspects relatifs à une commande. Cette cohérence n'est pas uniquement
       souhaitée pour les pages de références
       <span class="productname">PostgreSQL</span>, mais également pour les pages de
       références fournies par le système d'exploitation et les autres paquetages.
       C'est pour cela que les règles suivantes ont été développées. Elles sont, pour la
       plupart, cohérentes avec les règles similaires établies pour
       différents systèmes d'exploitation.
      </p><p>
       Les pages de référence qui décrivent des commandes exécutables doivent
       contenir les sections qui suivent dans l'ordre indiqué. Les sections qui ne sont pas
       applicables peuvent être omises. Des sections de premier niveau
       additionnelles ne doivent être utilisées que dans des circonstances
       particulières ; dans la
       plupart des cas, les informations qui y figureraient relèvent de la
       section <span class="quote">« <span class="quote">Usage</span> »</span>.
       </p><div class="variablelist"><dl class="variablelist"><dt id="DOCGUIDE-STYLE-REF-PAGES-NAME"><span class="term">Nom</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-NAME" class="id_link">#</a></dt><dd><p>
           Cette section est produite automatiquement. Elle contient le nom de la
           commande et une courte phrase résumant sa fonctionnalité.
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-SYNOPSIS"><span class="term">Synopsis</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-SYNOPSIS" class="id_link">#</a></dt><dd><p>
           Cette section contient le schéma syntaxique de la commande. Le synopsis
           ne doit en général pas lister toutes les options de la commande, cela
           se fait juste au dessous. À la place, il est important de lister les
           composantes majeures de la ligne de commande comme, par exemple,
           l'emplacement des fichiers d'entrée et sortie.
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-DESCRIPTION"><span class="term">Description</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-DESCRIPTION" class="id_link">#</a></dt><dd><p>
           Plusieurs paragraphes décrivant ce que permet de faire la commande.
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-OPTIONS"><span class="term">Options</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-OPTIONS" class="id_link">#</a></dt><dd><p>
           Une liste décrivant chacune des options de la ligne de commande. S'il y
           a beaucoup d'options, il est possible d'utiliser des sous-sections.
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-EXIT-STATUS"><span class="term">Code de sortie</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-EXIT-STATUS" class="id_link">#</a></dt><dd><p>
           Si le programme utilise 0 en cas de succès et une valeur non-nulle
           dans le cas contraire, il n'est pas nécessaire de le documenter.
           S'il y a une signification
           particulière au code de retour différent de zéro, c'est ici qu'ils
           faut décrire les codes de retour.
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-USAGE"><span class="term">Utilisation</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-USAGE" class="id_link">#</a></dt><dd><p>
           Décrire ici tout sous-programme ou interface de lancement du programme. Si
           le programme n'est pas interactif, cette section peut être
           omise. Dans les autres cas, cette section est un fourre-tout pour les
           fonctionnalités disponibles lors de l'utilisation du programme.
           Utiliser des sous-sections si cela est approprié.
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-ENVIRONMENT"><span class="term">Environnement</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-ENVIRONMENT" class="id_link">#</a></dt><dd><p>
           Lister ici toute variable d'environnement utilisable.
           Il est préférable de ne rien omettre. Même des variables
           qui semblent triviales, comme
           <code class="envar">SHELL</code>, peuvent être d'un quelconque intérêt pour
           l'utilisateur.
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-FILES"><span class="term">Fichiers</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-FILES" class="id_link">#</a></dt><dd><p>
           Lister tout fichier que le programme peut accéder, même
           implicitement. Les fichiers d'entrée ou de sortie
           indiqués sur la ligne de commande ne sont pas listés, mais plutôt les fichiers de
           configuration, etc.
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-DIAGNOSTICS"><span class="term">Diagnostics</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-DIAGNOSTICS" class="id_link">#</a></dt><dd><p>
           C'est ici que l'ont trouve l'explication de tout message inhabituel
           produit par le programme. Il est inutile de lister tous les messages
           d'erreur possibles. C'est un travail considérable et cela n'a que peu
           d'intérêt dans la pratique. En revanche, si les messages d'erreurs ont un format
           particulier, que l'utilisateur peut traiter, c'est dans cette section
           que ce format doit être décrit.
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-NOTES"><span class="term">Notes</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-NOTES" class="id_link">#</a></dt><dd><p>
           Tout ce qui ne peut être contenu dans les autres sections peut être
           placé ici. En particulier les bogues, les
           carences d'une implantation, les considérations de sécurité et les
           problèmes de compatibilité.
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-EXAMPLES"><span class="term">Exemples</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-EXAMPLES" class="id_link">#</a></dt><dd><p>
           Les exemples.
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-HISTORY"><span class="term">Historique</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-HISTORY" class="id_link">#</a></dt><dd><p>
           S'il y a eu des échéances majeures dans l'histoire du programme, elles
           peuvent être listées ici. Habituellement, cette section peut être omise.
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-AUTHOR"><span class="term">Author</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-AUTHOR" class="id_link">#</a></dt><dd><p>
           Auteur (seulement utilisé dans la section des modules supplémentaires)
          </p></dd><dt id="DOCGUIDE-STYLE-REF-PAGES-SEE-ALSO"><span class="term">Voir aussi</span> <a href="#DOCGUIDE-STYLE-REF-PAGES-SEE-ALSO" class="id_link">#</a></dt><dd><p>
           Des références croisées, listées dans l'ordre suivant : pages de
           référence vers d'autres commandes <span class="productname">PostgreSQL</span>,
           pages de référence de commandes SQL de
           <span class="productname">PostgreSQL</span>, citation des manuels
           <span class="productname">PostgreSQL</span>, autres pages de référence
           (système d'exploitation, autres paquetages, par exemple), autre
           documentation. Les éléments d'un même groupe sont listés dans l'ordre
           alphabétique.
          </p></dd></dl></div><p>
      </p><p>
       Les pages de référence qui décrivent les commandes SQL doivent contenir les
       sections suivantes : <span class="quote">« <span class="quote">Nom</span> »</span>, <span class="quote">« <span class="quote">Synopsis</span> »</span>,
       <span class="quote">« <span class="quote">Description</span> »</span>, <span class="quote">« <span class="quote">Paramètres</span> »</span>,
       <span class="quote">« <span class="quote">Sorties</span> »</span>, <span class="quote">« <span class="quote">Notes</span> »</span>, <span class="quote">« <span class="quote">Exemples</span> »</span>,
       <span class="quote">« <span class="quote">Compatibilité</span> »</span>, <span class="quote">« <span class="quote">Historique</span> »</span>, <span class="quote">« <span class="quote">Voir
        aussi</span> »</span>. La section
       <span class="quote">« <span class="quote">Paramètres</span> »</span> est identique à la section
       <span class="quote">« <span class="quote">Options</span> »</span> mais elle offre plus de
       liberté sur les clauses qui peuvent être listées. La section
       <span class="quote">« <span class="quote">Sorties</span> »</span>
       n'est nécessaire que si la commande renvoie autre chose
       qu'un complément de commande par défaut. La section
       <span class="quote">« <span class="quote">Compatibilité</span> »</span> doit
       expliquer dans quelle mesure une commande se conforme au standard SQL,
       ou avec quel autre système de gestion de base de données elle est
       compatible. La section <span class="quote">« <span class="quote">Voir aussi</span> »</span> des commandes SQL doit lister les
       commandes SQL avant de faire référence aux programmes.
      </p></div></div></div></body></html>