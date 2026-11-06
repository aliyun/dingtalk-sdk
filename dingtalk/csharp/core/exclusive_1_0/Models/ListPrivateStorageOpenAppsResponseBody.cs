// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkexclusive_1_0.Models
{
    public class ListPrivateStorageOpenAppsResponseBody : TeaModel {
        [NameInMap("apps")]
        [Validation(Required=false)]
        public List<ListPrivateStorageOpenAppsResponseBodyApps> Apps { get; set; }
        public class ListPrivateStorageOpenAppsResponseBodyApps : TeaModel {
            [NameInMap("appName")]
            [Validation(Required=false)]
            public string AppName { get; set; }

            [NameInMap("clientId")]
            [Validation(Required=false)]
            public string ClientId { get; set; }

        }

        [NameInMap("hasMore")]
        [Validation(Required=false)]
        public bool? HasMore { get; set; }

        [NameInMap("nextToken")]
        [Validation(Required=false)]
        public string NextToken { get; set; }

    }

}
