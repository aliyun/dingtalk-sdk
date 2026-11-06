// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkexclusive_1_0.Models
{
    public class BatchChangePrivateStorageOpenAppsRequest : TeaModel {
        [NameInMap("deleteClientIds")]
        [Validation(Required=false)]
        public List<string> DeleteClientIds { get; set; }

        [NameInMap("saveClientIds")]
        [Validation(Required=false)]
        public List<string> SaveClientIds { get; set; }

    }

}
