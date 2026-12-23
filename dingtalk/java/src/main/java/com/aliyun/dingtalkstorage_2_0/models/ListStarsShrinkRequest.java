// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkstorage_2_0.models;

import com.aliyun.tea.*;

public class ListStarsShrinkRequest extends TeaModel {
    @NameInMap("maxResults")
    public Long maxResults;

    @NameInMap("nextToken")
    public String nextToken;

    @NameInMap("operatorId")
    public String operatorId;

    @NameInMap("orderBy")
    public String orderBy;

    @NameInMap("sortType")
    public String sortType;

    @NameInMap("supportResourceTypes")
    public String supportResourceTypesShrink;

    public static ListStarsShrinkRequest build(java.util.Map<String, ?> map) throws Exception {
        ListStarsShrinkRequest self = new ListStarsShrinkRequest();
        return TeaModel.build(map, self);
    }

    public ListStarsShrinkRequest setMaxResults(Long maxResults) {
        this.maxResults = maxResults;
        return this;
    }
    public Long getMaxResults() {
        return this.maxResults;
    }

    public ListStarsShrinkRequest setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public ListStarsShrinkRequest setOperatorId(String operatorId) {
        this.operatorId = operatorId;
        return this;
    }
    public String getOperatorId() {
        return this.operatorId;
    }

    public ListStarsShrinkRequest setOrderBy(String orderBy) {
        this.orderBy = orderBy;
        return this;
    }
    public String getOrderBy() {
        return this.orderBy;
    }

    public ListStarsShrinkRequest setSortType(String sortType) {
        this.sortType = sortType;
        return this;
    }
    public String getSortType() {
        return this.sortType;
    }

    public ListStarsShrinkRequest setSupportResourceTypesShrink(String supportResourceTypesShrink) {
        this.supportResourceTypesShrink = supportResourceTypesShrink;
        return this;
    }
    public String getSupportResourceTypesShrink() {
        return this.supportResourceTypesShrink;
    }

}
