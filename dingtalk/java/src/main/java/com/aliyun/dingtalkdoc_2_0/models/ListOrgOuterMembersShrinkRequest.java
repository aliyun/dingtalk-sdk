// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdoc_2_0.models;

import com.aliyun.tea.*;

public class ListOrgOuterMembersShrinkRequest extends TeaModel {
    @NameInMap("dentryUuids")
    public String dentryUuidsShrink;

    @NameInMap("maxResults")
    public Integer maxResults;

    @NameInMap("memberTypes")
    public String memberTypesShrink;

    @NameInMap("nextToken")
    public String nextToken;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("operatorId")
    public String operatorId;

    public static ListOrgOuterMembersShrinkRequest build(java.util.Map<String, ?> map) throws Exception {
        ListOrgOuterMembersShrinkRequest self = new ListOrgOuterMembersShrinkRequest();
        return TeaModel.build(map, self);
    }

    public ListOrgOuterMembersShrinkRequest setDentryUuidsShrink(String dentryUuidsShrink) {
        this.dentryUuidsShrink = dentryUuidsShrink;
        return this;
    }
    public String getDentryUuidsShrink() {
        return this.dentryUuidsShrink;
    }

    public ListOrgOuterMembersShrinkRequest setMaxResults(Integer maxResults) {
        this.maxResults = maxResults;
        return this;
    }
    public Integer getMaxResults() {
        return this.maxResults;
    }

    public ListOrgOuterMembersShrinkRequest setMemberTypesShrink(String memberTypesShrink) {
        this.memberTypesShrink = memberTypesShrink;
        return this;
    }
    public String getMemberTypesShrink() {
        return this.memberTypesShrink;
    }

    public ListOrgOuterMembersShrinkRequest setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public ListOrgOuterMembersShrinkRequest setOperatorId(String operatorId) {
        this.operatorId = operatorId;
        return this;
    }
    public String getOperatorId() {
        return this.operatorId;
    }

}
