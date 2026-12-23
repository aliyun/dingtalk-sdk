// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkstorage_2_0.models;

import com.aliyun.tea.*;

public class ListRecentsShrinkRequest extends TeaModel {
    @NameInMap("fileTypes")
    public String fileTypesShrink;

    @NameInMap("maxResults")
    public Long maxResults;

    @NameInMap("nextToken")
    public String nextToken;

    @NameInMap("operateTypes")
    public String operateTypesShrink;

    @NameInMap("operatorId")
    public String operatorId;

    public static ListRecentsShrinkRequest build(java.util.Map<String, ?> map) throws Exception {
        ListRecentsShrinkRequest self = new ListRecentsShrinkRequest();
        return TeaModel.build(map, self);
    }

    public ListRecentsShrinkRequest setFileTypesShrink(String fileTypesShrink) {
        this.fileTypesShrink = fileTypesShrink;
        return this;
    }
    public String getFileTypesShrink() {
        return this.fileTypesShrink;
    }

    public ListRecentsShrinkRequest setMaxResults(Long maxResults) {
        this.maxResults = maxResults;
        return this;
    }
    public Long getMaxResults() {
        return this.maxResults;
    }

    public ListRecentsShrinkRequest setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public ListRecentsShrinkRequest setOperateTypesShrink(String operateTypesShrink) {
        this.operateTypesShrink = operateTypesShrink;
        return this;
    }
    public String getOperateTypesShrink() {
        return this.operateTypesShrink;
    }

    public ListRecentsShrinkRequest setOperatorId(String operatorId) {
        this.operatorId = operatorId;
        return this;
    }
    public String getOperatorId() {
        return this.operatorId;
    }

}
