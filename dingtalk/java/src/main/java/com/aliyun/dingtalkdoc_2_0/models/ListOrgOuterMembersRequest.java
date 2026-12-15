// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdoc_2_0.models;

import com.aliyun.tea.*;

public class ListOrgOuterMembersRequest extends TeaModel {
    @NameInMap("dentryUuids")
    public java.util.List<String> dentryUuids;

    @NameInMap("maxResults")
    public Integer maxResults;

    @NameInMap("memberTypes")
    public java.util.List<String> memberTypes;

    @NameInMap("nextToken")
    public String nextToken;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("operatorId")
    public String operatorId;

    public static ListOrgOuterMembersRequest build(java.util.Map<String, ?> map) throws Exception {
        ListOrgOuterMembersRequest self = new ListOrgOuterMembersRequest();
        return TeaModel.build(map, self);
    }

    public ListOrgOuterMembersRequest setDentryUuids(java.util.List<String> dentryUuids) {
        this.dentryUuids = dentryUuids;
        return this;
    }
    public java.util.List<String> getDentryUuids() {
        return this.dentryUuids;
    }

    public ListOrgOuterMembersRequest setMaxResults(Integer maxResults) {
        this.maxResults = maxResults;
        return this;
    }
    public Integer getMaxResults() {
        return this.maxResults;
    }

    public ListOrgOuterMembersRequest setMemberTypes(java.util.List<String> memberTypes) {
        this.memberTypes = memberTypes;
        return this;
    }
    public java.util.List<String> getMemberTypes() {
        return this.memberTypes;
    }

    public ListOrgOuterMembersRequest setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public ListOrgOuterMembersRequest setOperatorId(String operatorId) {
        this.operatorId = operatorId;
        return this;
    }
    public String getOperatorId() {
        return this.operatorId;
    }

}
