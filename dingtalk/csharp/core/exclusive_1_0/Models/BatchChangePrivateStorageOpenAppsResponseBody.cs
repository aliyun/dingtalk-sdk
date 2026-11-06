// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkexclusive_1_0.Models
{
    public class BatchChangePrivateStorageOpenAppsResponseBody : TeaModel {
        [NameInMap("deletedClientIds")]
        [Validation(Required=false)]
        public List<string> DeletedClientIds { get; set; }

        [NameInMap("failures")]
        [Validation(Required=false)]
        public List<BatchChangePrivateStorageOpenAppsResponseBodyFailures> Failures { get; set; }
        public class BatchChangePrivateStorageOpenAppsResponseBodyFailures : TeaModel {
            [NameInMap("clientId")]
            [Validation(Required=false)]
            public string ClientId { get; set; }

            [NameInMap("code")]
            [Validation(Required=false)]
            public string Code { get; set; }

            [NameInMap("message")]
            [Validation(Required=false)]
            public string Message { get; set; }

            [NameInMap("operation")]
            [Validation(Required=false)]
            public string Operation { get; set; }

        }

        [NameInMap("savedClientIds")]
        [Validation(Required=false)]
        public List<string> SavedClientIds { get; set; }

    }

}
