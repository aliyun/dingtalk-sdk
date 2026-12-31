// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontact_1_0.Models
{
    public class GetContactBenefitUsageResponseBody : TeaModel {
        [NameInMap("contacts")]
        [Validation(Required=false)]
        public GetContactBenefitUsageResponseBodyContacts Contacts { get; set; }
        public class GetContactBenefitUsageResponseBodyContacts : TeaModel {
            [NameInMap("limit")]
            [Validation(Required=false)]
            public long? Limit { get; set; }

            [NameInMap("used")]
            [Validation(Required=false)]
            public long? Used { get; set; }

        }

        [NameInMap("enterpriseAccounts")]
        [Validation(Required=false)]
        public GetContactBenefitUsageResponseBodyEnterpriseAccounts EnterpriseAccounts { get; set; }
        public class GetContactBenefitUsageResponseBodyEnterpriseAccounts : TeaModel {
            [NameInMap("limit")]
            [Validation(Required=false)]
            public long? Limit { get; set; }

            [NameInMap("used")]
            [Validation(Required=false)]
            public long? Used { get; set; }

        }

        [NameInMap("seniorModeMembers")]
        [Validation(Required=false)]
        public GetContactBenefitUsageResponseBodySeniorModeMembers SeniorModeMembers { get; set; }
        public class GetContactBenefitUsageResponseBodySeniorModeMembers : TeaModel {
            [NameInMap("limit")]
            [Validation(Required=false)]
            public long? Limit { get; set; }

            [NameInMap("used")]
            [Validation(Required=false)]
            public long? Used { get; set; }

        }

    }

}
