<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models;

use AlibabaCloud\Tea\Model;

class ListOrgOuterMembersShrinkRequest extends Model
{
    /**
     * @var string
     */
    public $dentryUuidsShrink;

    /**
     * @var int
     */
    public $maxResults;

    /**
     * @var string
     */
    public $memberTypesShrink;

    /**
     * @var string
     */
    public $nextToken;

    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $operatorId;
    protected $_name = [
        'dentryUuidsShrink' => 'dentryUuids',
        'maxResults' => 'maxResults',
        'memberTypesShrink' => 'memberTypes',
        'nextToken' => 'nextToken',
        'operatorId' => 'operatorId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->dentryUuidsShrink) {
            $res['dentryUuids'] = $this->dentryUuidsShrink;
        }
        if (null !== $this->maxResults) {
            $res['maxResults'] = $this->maxResults;
        }
        if (null !== $this->memberTypesShrink) {
            $res['memberTypes'] = $this->memberTypesShrink;
        }
        if (null !== $this->nextToken) {
            $res['nextToken'] = $this->nextToken;
        }
        if (null !== $this->operatorId) {
            $res['operatorId'] = $this->operatorId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return ListOrgOuterMembersShrinkRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['dentryUuids'])) {
            $model->dentryUuidsShrink = $map['dentryUuids'];
        }
        if (isset($map['maxResults'])) {
            $model->maxResults = $map['maxResults'];
        }
        if (isset($map['memberTypes'])) {
            $model->memberTypesShrink = $map['memberTypes'];
        }
        if (isset($map['nextToken'])) {
            $model->nextToken = $map['nextToken'];
        }
        if (isset($map['operatorId'])) {
            $model->operatorId = $map['operatorId'];
        }

        return $model;
    }
}
