---
title: "47.5. Visibilité des modifications de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-node">Visibilité des modifications de données</span><div class="supported-versions">Supported Versions: <a href="../18/spi-visibility.html">18</a> / <a href="../17/spi-visibility.html">17</a> / <a href="../16/spi-visibility.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-start-transaction.html" title="SPI_start_transaction">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi.html" title="Chapitre 47. Interface de programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-exemples.html" title="47.6. Exemples">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_start_transaction </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 47.6. Exemples</td></tr></table></div></div>

## 47\.5\. Visibilité des modifications de données { id="SPI-VISIBILITY" }

<div class="pgContent"><p>
    Les règles suivantes gouvernent la visibilité des modifications de données dans
    les fonctions qui utilisent SPI (ou tout autre fonction C) :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Pendant l'exécution de la commande SQL, toute modification de données faite par
       la commande est invisible à la commande. Par exemple, dans la commande :
       </p><pre class="programlisting">INSERT INTO a SELECT * FROM a;
       </pre><p>
       les lignes insérées sont invisibles à la partie <code class="command">SELECT</code>.
      </p></li><li class="listitem"><p>
       Les modifications effectuées par une commande C sont visibles par toutes
       les commandes qui sont lancées après C, peu importe qu'elles soient
       lancées à l'intérieur de C (pendant l'exécution de C) ou après que C soit
       terminée.
      </p></li><li class="listitem"><p>
       Les commandes exécutées via SPI à l'intérieur d'une fonction appelée
       par une commande SQL (soit une fonction ordinaire, soit un trigger)
       suivent une des règles ci-dessus suivant le commutateur
       lecture/écriture passé à SPI. Les commandes exécutées en mode lecture
       seule suivent la première règle : elles ne peuvent pas voir
       les modifications de la commande appelante. Les commandes exécutées
       en mode lecture/écriture suivent la deuxième règle : elles
       peuvent voir toutes les modifications réalisées jusqu'à maintenant.
      </p></li><li class="listitem"><p>
       Tous les langages standards de procédures initialisent le mode
       lecture/écriture suivant l'attribut de volatilité de la fonction.
       Les commandes des fonctions <code class="literal">STABLE</code> et
       <code class="literal">IMMUTABLE</code> sont réalisées en mode lecture seule alors que
       les fonctions <code class="literal">VOLATILE</code> sont réalisées en mode
       lecture/écriture. Alors que les auteurs de fonctions C sont capables
       de violer cette convention, il est peu probable que cela soit une
       bonne idée de le faire.
      </p></li></ul></div><p>
   </p><p>
    La section suivante contient un exemple qui illustre
    l'application de ces règles.
   </p></div>
