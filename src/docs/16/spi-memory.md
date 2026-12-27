---
title: "47.3. Gestion de la mémoire"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-node">Gestion de la mémoire</span><div class="supported-versions">Supported Versions: <a href="../18/spi-memory.html">18</a> / <a href="../17/spi-memory.html">17</a> / <strong>16</strong> / <a href="../15/spi-memory.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-result-code-string.html" title="SPI_result_code_string">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi.html" title="Chapitre 47. Interface de programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-palloc.html" title="SPI_palloc">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_result_code_string </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_palloc</td></tr></table></div></div>

## 47\.3\. Gestion de la mémoire { id="SPI-MEMORY" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="refentrytitle"><a href="spi-spi-palloc.html">SPI_palloc</a></span><span class="refpurpose"> — alloue de la mémoire dans le contexte de mémoire
                                           courant</span></dt><dt><span class="refentrytitle"><a href="spi-realloc.html">SPI_repalloc</a></span><span class="refpurpose"> — ré-alloue de la mémoire dans le contexte de mémoire
                                             courant</span></dt><dt><span class="refentrytitle"><a href="spi-spi-pfree.html">SPI_pfree</a></span><span class="refpurpose"> — libère de la mémoire dans le contexte de mémoire
                                               courant</span></dt><dt><span class="refentrytitle"><a href="spi-spi-copytuple.html">SPI_copytuple</a></span><span class="refpurpose"> — effectue une copie d'une ligne dans le contexte de mémoire
                                                 courant</span></dt><dt><span class="refentrytitle"><a href="spi-spi-returntuple.html">SPI_returntuple</a></span><span class="refpurpose"> — prépare le renvoi d'une ligne en tant que Datum</span></dt><dt><span class="refentrytitle"><a href="spi-spi-modifytuple.html">SPI_modifytuple</a></span><span class="refpurpose"> — crée une ligne en remplaçant les champs sélectionnés d'une ligne
                                                     donnée</span></dt><dt><span class="refentrytitle"><a href="spi-spi-freetuple.html">SPI_freetuple</a></span><span class="refpurpose"> — libère une ligne allouée dans le contexte de mémoire
                                                       courant</span></dt><dt><span class="refentrytitle"><a href="spi-spi-freetupletable.html">SPI_freetuptable</a></span><span class="refpurpose"> — libère une série de lignes créée par <code class="function">SPI_execute</code> ou une
                                                         fonction semblable</span></dt><dt><span class="refentrytitle"><a href="spi-spi-freeplan.html">SPI_freeplan</a></span><span class="refpurpose"> — libère une requête préparée sauvegardée auparavant</span></dt></dl></div><p>
                                         <a id="id-1.8.12.10.2.1" class="indexterm"></a>
                                         <span class="productname">PostgreSQL</span> alloue de la mémoire dans des
                                         <em class="firstterm">contextes mémoire</em> qui
                                         donnent une méthode pratique pour
                                         gérer les allocations faites dans plusieurs endroits qui ont besoin de
                                         vivre pour des durées différentes. Détruire un contexte libère
                                         toute la mémoire qui y était allouée. Donc, il n'est pas nécessaire
                                         de garder la trace des objets individuels pour éviter les fuites de
                                         mémoire ; à la place,
                                         seul un petit nombre de contextes doivent être gérés.
                                         <code class="function">palloc</code> et les fonctions liées allouent de la mémoire
                                         du contexte <span class="quote">« <span class="quote">courant</span> »</span>.
                                        </p><p>
                                         <code class="function">SPI_connect</code> crée un nouveau contexte mémoire et
                                         le rend courant. <code class="function">SPI_finish</code> restaure le
                                         contexte mémoire précédant et détruit le contexte créé par
                                         <code class="function">SPI_connect</code>. Ces actions garantissent que les
                                         allocations temporaires de mémoire faites dans votre fonction C soient
                                         réclamées lors de la sortie de la fonction C, évitant les fuites de mémoire.
                                        </p><p>
                                         En revanche, si votre fonction C a besoin de renvoyer un objet dans de la
                                         mémoire allouée (tel que la valeur d'un type de donnée passé par référence),
                                         vous ne pouvez pas allouer cette mémoire en utilisant
                                         <code class="function">palloc</code>, au
                                         moins pas tant que vous êtes connecté à SPI. Si vous essayez, l'objet
                                         sera désalloué par <code class="function">SPI_finish</code> et votre fonction C
                                         ne fonctionnera pas de manière fiable. Pour résoudre ce problème, utilisez
                                         <code class="function">SPI_palloc</code> pour allouer de la mémoire pour votre objet
                                         de retour. <code class="function">SPI_palloc</code> alloue de la mémoire dans le
                                         <span class="quote">« <span class="quote">contexte de mémoire courant</span> »</span>, c'est-à-dire le contexte de
                                         mémoire qui était courant lorsque <code class="function">SPI_connect</code> a été
                                         appelée, ce qui est précisément le bon contexte pour une valeur renvoyée à
                                         partir de votre fonction C. Plusieurs autres procédures utilitaires décrites
                                         dans cette section renvoient également des objets créés dans le contexte
                                         mémoire de l'appelant.
                                        </p><p>
                                         Quand <code class="function">SPI_connect</code> est appelée, le contexte
                                         privé de la fonction C, qui est créé par
                                         <code class="function">SPI_connect</code>, est nommé le contexte courant. Toute
                                         allocation faîte par <code class="function">palloc</code>,
                                         <code class="function">repalloc</code> ou une fonction utilitaire SPI (à part celles
                                         décrites dans cette section) sont faites dans ce contexte. Quand une
                                         fonction C se déconnecte du gestionnaire SPI (via
                                         <code class="function">SPI_finish</code>), le contexte courant est restauré au
                                         contexte de mémoire courant et toutes les allocations faites dans
                                         le contexte de mémoire de la fonction C sont libérées et ne peuvent plus être
                                         utilisées.
                                        </p></div>
