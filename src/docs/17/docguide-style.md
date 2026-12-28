---
title: "J.6. Guide des styles"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="docguide.html">Documentation</a></span> » <span class="breadcrumb-node">Guide des styles</span><div class="supported-versions">Supported Versions: <a href="../18/docguide-style.html">18</a> / <strong>17</strong> / <a href="../16/docguide-style.html">16</a> / <a href="../15/docguide-style.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="docguide-authoring.html" title="J.5. Écriture de la documentation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> J.5. Écriture de la documentation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="docguide.html" title="Annexe J. Documentation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/docguide-style.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="limits.html" title="Annexe K. Limites PostgreSQL">Annexe K. Limites PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## J\.6\. Guide des styles { id="DOCGUIDE-STYLE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="docguide-style.html#DOCGUIDE-STYLE-REF-PAGES">J.6.1. Pages de références</a></span></dt></dl></div></div>

### J\.6\.1\. Pages de références { id="DOCGUIDE-STYLE-REF-PAGES" }

<div class="pgContent"><p>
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
      </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="docguide-authoring.html" title="J.5. Écriture de la documentation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> J.5. Écriture de la documentation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="docguide.html" title="Annexe J. Documentation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/docguide-style.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="limits.html" title="Annexe K. Limites PostgreSQL">Annexe K. Limites PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/docguide-style.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/docguide.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
