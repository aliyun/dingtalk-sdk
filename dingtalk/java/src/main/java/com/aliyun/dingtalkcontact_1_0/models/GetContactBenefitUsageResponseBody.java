// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class GetContactBenefitUsageResponseBody extends TeaModel {
    @NameInMap("contacts")
    public GetContactBenefitUsageResponseBodyContacts contacts;

    @NameInMap("enterpriseAccounts")
    public GetContactBenefitUsageResponseBodyEnterpriseAccounts enterpriseAccounts;

    @NameInMap("seniorModeMembers")
    public GetContactBenefitUsageResponseBodySeniorModeMembers seniorModeMembers;

    public static GetContactBenefitUsageResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetContactBenefitUsageResponseBody self = new GetContactBenefitUsageResponseBody();
        return TeaModel.build(map, self);
    }

    public GetContactBenefitUsageResponseBody setContacts(GetContactBenefitUsageResponseBodyContacts contacts) {
        this.contacts = contacts;
        return this;
    }
    public GetContactBenefitUsageResponseBodyContacts getContacts() {
        return this.contacts;
    }

    public GetContactBenefitUsageResponseBody setEnterpriseAccounts(GetContactBenefitUsageResponseBodyEnterpriseAccounts enterpriseAccounts) {
        this.enterpriseAccounts = enterpriseAccounts;
        return this;
    }
    public GetContactBenefitUsageResponseBodyEnterpriseAccounts getEnterpriseAccounts() {
        return this.enterpriseAccounts;
    }

    public GetContactBenefitUsageResponseBody setSeniorModeMembers(GetContactBenefitUsageResponseBodySeniorModeMembers seniorModeMembers) {
        this.seniorModeMembers = seniorModeMembers;
        return this;
    }
    public GetContactBenefitUsageResponseBodySeniorModeMembers getSeniorModeMembers() {
        return this.seniorModeMembers;
    }

    public static class GetContactBenefitUsageResponseBodyContacts extends TeaModel {
        @NameInMap("limit")
        public Long limit;

        @NameInMap("used")
        public Long used;

        public static GetContactBenefitUsageResponseBodyContacts build(java.util.Map<String, ?> map) throws Exception {
            GetContactBenefitUsageResponseBodyContacts self = new GetContactBenefitUsageResponseBodyContacts();
            return TeaModel.build(map, self);
        }

        public GetContactBenefitUsageResponseBodyContacts setLimit(Long limit) {
            this.limit = limit;
            return this;
        }
        public Long getLimit() {
            return this.limit;
        }

        public GetContactBenefitUsageResponseBodyContacts setUsed(Long used) {
            this.used = used;
            return this;
        }
        public Long getUsed() {
            return this.used;
        }

    }

    public static class GetContactBenefitUsageResponseBodyEnterpriseAccounts extends TeaModel {
        @NameInMap("limit")
        public Long limit;

        @NameInMap("used")
        public Long used;

        public static GetContactBenefitUsageResponseBodyEnterpriseAccounts build(java.util.Map<String, ?> map) throws Exception {
            GetContactBenefitUsageResponseBodyEnterpriseAccounts self = new GetContactBenefitUsageResponseBodyEnterpriseAccounts();
            return TeaModel.build(map, self);
        }

        public GetContactBenefitUsageResponseBodyEnterpriseAccounts setLimit(Long limit) {
            this.limit = limit;
            return this;
        }
        public Long getLimit() {
            return this.limit;
        }

        public GetContactBenefitUsageResponseBodyEnterpriseAccounts setUsed(Long used) {
            this.used = used;
            return this;
        }
        public Long getUsed() {
            return this.used;
        }

    }

    public static class GetContactBenefitUsageResponseBodySeniorModeMembers extends TeaModel {
        @NameInMap("limit")
        public Long limit;

        @NameInMap("used")
        public Long used;

        public static GetContactBenefitUsageResponseBodySeniorModeMembers build(java.util.Map<String, ?> map) throws Exception {
            GetContactBenefitUsageResponseBodySeniorModeMembers self = new GetContactBenefitUsageResponseBodySeniorModeMembers();
            return TeaModel.build(map, self);
        }

        public GetContactBenefitUsageResponseBodySeniorModeMembers setLimit(Long limit) {
            this.limit = limit;
            return this;
        }
        public Long getLimit() {
            return this.limit;
        }

        public GetContactBenefitUsageResponseBodySeniorModeMembers setUsed(Long used) {
            this.used = used;
            return this;
        }
        public Long getUsed() {
            return this.used;
        }

    }

}
